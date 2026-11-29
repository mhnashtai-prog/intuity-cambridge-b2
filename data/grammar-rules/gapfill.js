/* the Check moment's reward (11 Nov 2026): loads /tools/check-reward.js */
(function(){ if(window.CheckReward) return; var s=document.createElement('script'); s.src='/tools/check-reward.js?v=2'; (document.head||document.documentElement).appendChild(s); })();
/* INTUITY — shared gap-fill engine.

   Each quiz page is a thin shell: it sets window.QUIZ_DATA to the name of its
   data file, then loads this script. Everything else — parsing, marking,
   scoring, one-blank and two-blank items — lives here, so a fix lands on
   every quiz at once instead of being copied five times and drifting.
*/
/* The host page passes the data file as ?json=... so one quiz shell can
       serve several rule sets. Fall back to the default when it is absent,
       and refuse anything that is not a same-origin relative path. */
    const DATA_URL = (function () {
      const fallback = '../../data/grammar-rules/' + (window.QUIZ_DATA || '') + '.json';
      const asked = new URLSearchParams(location.search).get('json');
      if (!asked) return fallback;
      if (/^[a-z]+:/i.test(asked) || asked.startsWith('//')) return fallback;
      /* The shell page passes its own -rules.json here, which holds the
         Explore and Practice content and has no gapfill key at all. Only
         take the parameter when it names a quiz data file. */
      if (!/gapfill|complete/i.test(asked)) return fallback;
      return asked;
    })();

    let allTests = [];
    let BASE_TESTS = 0;   /* the topic's own sets; mixes come after */
    let currentTest = 0;
    let userAnswers = {};
    let isChecked = false;
    let retryRound = false, firstWrong = new Set();

    /* ─────────── answers ─────────── */

    /* Phones convert ' to ’ whether the student wants it or not, so
       "wasn't built" has to match "wasn’t built", or half the negatives in
       a set mark wrong because of a keyboard's decision. */
    function normalizeAnswer(answer) {
      return String(answer || '')
        .toLowerCase()
        /* Anything a keyboard might produce where an apostrophe belongs.
           Phones give curly quotes; a Portuguese or Spanish layout gives the
           acute accent from the dead key beside Enter, so "can´t" has to
           match "can't" or every negative marks wrong for a learner using
           the keyboard in front of them. */
        .replace(/[\u2018\u2019\u201A\u201B\u02BC\u02B9\u02BB\u00B4\u0060\u00AB\u00BB\u2032]/g, "'")
        /* 29 Nov 2026 (the owner: "check the games where the kids are not penalised"): one answer, any
           spelling of its contractions, as the Challenge boards mark (GameKit.same). "would not be" counts
           where the key says "wouldn't be". 'd and 's are left alone: 'd is had OR would, the very
           thing being tested. */
.replace(/\bwon't\b/g, 'will not').replace(/\bcan't\b/g, 'can not').replace(/\bcannot\b/g, 'can not')
        .replace(/\bshan't\b/g, 'shall not').replace(/n't\b/g, ' not').replace(/'ve\b/g, ' have').replace(/'ll\b/g, ' will')
        .replace(/'re\b/g, ' are').replace(/\bi'm\b/g, 'i am')
        .trim()
        .replace(/\s+/g, ' ');
    }

    /* Two-blank items store both halves in one string joined by " / ",
       so every comparison works on parts, and a one-blank item is just
       the single-part case. */
    function splitParts(value) {
      return String(value || '').split('/').map(normalizeAnswer);
    }

    /* Data may carry `alternatives` (array) or the older single
       `alternativeAnswer`. Accept either shape so a half-updated folder
       still works. */
    function acceptedAnswers(item) {
      const list = [item.answer];
      if (Array.isArray(item.alternatives)) list.push(...item.alternatives);
      else if (item.alternativeAnswer) list.push(item.alternativeAnswer);
      return list.filter(Boolean);
    }

    function isAnswerCorrect(item, given) {
      const got = splitParts(given);
      return acceptedAnswers(item).some(function (accepted) {
        const want = splitParts(accepted);
        return want.length === got.length && want.every((p, i) => p === got[i]);
      });
    }

    /* A two-blank item is only answered when both halves have something in
       them: joining two empty boxes still produces " / ", which used to
       read as a filled-in answer and opened the Submit gate on untouched
       items. */
    function isAnswered(item, value) {
      const parts = splitParts(value);
      const needed = item.blanks === 2 ? 2 : 1;
      if (parts.length < needed) return false;
      for (let i = 0; i < needed; i++) if (!parts[i]) return false;
      return true;
    }

    function countAnswered() {
      return allTests[currentTest].sentences
        .filter((item, idx) => isAnswered(item, userAnswers[idx])).length;
    }

    /* ─────────── text ─────────── */

    function escapeHtml(value) {
      return String(value).replace(/[&<>"']/g, function (c) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
      });
    }

    function boxWidth(value, min) {
      const len = String(value).length || 3;
      /* Two things made long answers disappear inside their own box.
         8px per character assumed a narrow face — Space Grotesk at weight 600
         averages nearer 9.6px at 16px — and the +20 was a guess made when the
         slot was an underline with almost no padding. The capsule adds a full
         2em of horizontal padding, about 32px, which was never counted.
         "wouldn't have forgotten" is 23 characters: the old formula asked for
         204px, of which 32px went to padding, leaving 172px for 220px of text.
         The end of the word simply scrolled out of sight. */
      return Math.max(Math.round(len * 9.6) + 40, min);
    }

    function highlightOnce(text, verb) {
      if (!verb) return { text: text, hit: false };
      const escaped = verb.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      const re = new RegExp('\\b' + escaped + '\\b', 'i');
      if (!re.test(text)) return { text: text, hit: false };
      return { text: text.replace(re, '<span class="main-verb">$&</span>'), hit: true };
    }

    /* A cue can sit either side of the gap, so walk the segments in reading
       order and stop at the first match.

       An item may also carry several cues rather than one: a tense is often
       forced by a pair of time markers ("for" … "now"), and highlighting only
       the first would point at half the evidence. Each cue is matched once,
       independently. */
    function cuesOf(item) {
      const raw = item.highlightVerb !== undefined ? item.highlightVerb : item.keywords;
      if (Array.isArray(raw)) return raw.filter(Boolean);
      return raw ? [raw] : [];
    }

    function highlightSegments(segments, cues) {
      const list = Array.isArray(cues) ? cues : (cues ? [cues] : []);
      let out = segments.slice();
      for (const cue of list) {
        let found = false;
        out = out.map(function (segment) {
          if (found) return segment;
          const result = highlightOnce(segment, cue);
          found = result.hit;
          return result.text;
        });
      }
      return out;
    }

    /* One parser for both shapes. Two-blank items may or may not carry a
       verb hint, so the hinted pattern is tried first. */
    function parseSentence(item) {
      let m;
      if (item.blanks === 2) {
        m = item.text.match(/(.*?)_____(.*?)_____ \(([^)]+)\)(.*)/);
        if (m) return { blanks: 2, pre: m[1], mid: m[2], hint: m[3], post: m[4] };
        m = item.text.match(/(.*?)_____(.*?)_____(.*)/);
        if (m) return { blanks: 2, pre: m[1], mid: m[2], hint: '', post: m[3] };
        return null;
      }
      m = item.text.match(/(.*?)_____ \(([^)]+)\)(.*)/);
      if (m) return { blanks: 1, pre: m[1], hint: m[2], post: m[3] };
      /* Not every gap names a verb. Linking words, relative pronouns and
         articles are asked for with a bare gap — "She _____ speaks Spanish"
         — and those items used to vanish from the page because the parser
         insisted on a bracketed hint. */
      m = item.text.match(/(.*?)_____(.*)/);
      if (m) return { blanks: 1, pre: m[1], hint: '', post: m[2] };
      return null;
    }

    /* ─────────── why an answer was wrong ─────────── */

    /* Showing the correct form tells a student what to write. It does not
       tell them why, so the same item is missed again next week. The rule
       that governs each item is already in the data — this indexes the
       explanations so a wrong answer can carry one. */
    let RULE_INDEX = {};

    /* WHY? (28 Nov 2026, the Rules blueprint): a rule that carries its card's lines
       (rules[].lines, Conditionals first) gets a Why? beside its form on a "Not yet";
       it opens the rule card (/tools/rule-card.js). Matched by the item's form, so it
       works in the mixed Sets too, then by the test's id. */
    let RULE_CARDS = {}, RULE_BY_FORM = {}, RULE_TOPIC = '';
    function indexCards(data) {
      RULE_CARDS = {}; RULE_BY_FORM = {}; RULE_TOPIC = data.title || '';
      (Array.isArray(data.rules) ? data.rules : []).forEach(function (r) {
        if (!r || !Array.isArray(r.lines) || !r.lines.length) return;
        RULE_CARDS[r.id] = r;
        if (r.structure) RULE_BY_FORM[String(r.structure).trim().toLowerCase()] = r;
      });
      if (Object.keys(RULE_CARDS).length && !window.RuleCard) {
        const sc = document.createElement('script'); sc.src = '/tools/rule-card.js?v=1'; document.head.appendChild(sc);
      }
    }
    function cardFor(item) {
      const f = String(item.rule || '').trim().toLowerCase();
      if (f && RULE_BY_FORM[f]) return RULE_BY_FORM[f];
      const t = allTests[currentTest];
      return t && RULE_CARDS[t.id] || null;
    }
    window.__gfWhy = function (id) { if (window.RuleCard && RULE_CARDS[id]) RuleCard.show(RULE_CARDS[id], RULE_TOPIC); };

    function indexRules(data) {
      RULE_INDEX = {};
      indexCards(data || {});

      /* A topic may file its rules as sections in an array, each with a
         `structure` and the `explanation` of when to use it. Index those
         first so an item whose `rule` is a structure can show the reason
         behind it. */
      if (Array.isArray(data.rules)) {
        for (const section of data.rules) {
          if (section && section.structure) {
            RULE_INDEX[section.structure.trim().toLowerCase()] = {
              pattern: section.structure,
              example: section.explanation
            };
          }
        }
      }

      const cats = (data.rules && data.rules.categories) || [];
      for (const cat of cats) {
        for (const group of ['verbs', 'phrases', 'prepositions', 'go_activities']) {
          /* Most groups are arrays of entries, but a few are a single entry
             object (go_activities). Accept either rather than assuming. */
          const raw = cat[group];
          const entries = Array.isArray(raw) ? raw : (raw ? [raw] : []);
          for (const entry of entries) {
            if (entry && entry.pattern) {
              RULE_INDEX[entry.pattern.trim().toLowerCase()] = entry;
            }
          }
        }
      }
    }

    /* Two tiers, so this never depends on a lookup succeeding: the item's own
       rule always shows, and a worked example is added when the rule matches
       a documented pattern. Items with no rule at all get nothing. */
    function ruleNoteHtml(item) {
      const rule = (item.rule || '').trim();
      if (!rule) return '';

      /* a rule with a card shows its form and Why?; the card holds the explanation, so the
         paragraph no longer repeats under every sentence (28 Nov 2026, the Rules blueprint) */
      const card = cardFor(item);
      if (card) return '<div class="rule-note" style="flex-direction:row;flex-wrap:wrap;align-items:center;gap:.35rem .6rem"><span class="rule-pattern">' + escapeHtml(rule) + '</span>' +
        '<button type="button" class="rc-why" style="margin:0" onclick="__gfWhy(\'' + escapeHtml(card.id) + '\')">Why?</button></div>';
      const entry = RULE_INDEX[rule.toLowerCase()];
      let html = '<div class="rule-note"><span class="rule-pattern">' + escapeHtml(rule) + '</span>';
      if (entry && entry.example) {
        html += '<span class="rule-example">' + escapeHtml(entry.example) + '</span>';
      }
      if (entry && entry.negative) {
        html += '<span class="rule-negative">' + escapeHtml(entry.negative) + '</span>';
      }
      return html + '</div>';
    }

    /* ─────────── loading ─────────── */

    /* Three shapes exist across the topics:
         merged     -> data.gapfill.tests   (conditionals, past-modals)
         standalone -> data.tests           (tenses-gapfill.json)
         bare array -> data                 (older files)
       A topic whose merged file has no gapfill key still keeps its tests in
       <topic>-gapfill.json, so try that before giving up. Reading the merged
       file and finding nothing is what produced "No tests found". */
    function testsIn(data){
      if (!data) return [];
      if (Array.isArray(data)) return data;
      if (data.gapfill && Array.isArray(data.gapfill.tests)) return data.gapfill.tests;
      if (Array.isArray(data.tests)) return data.tests;
      /* A fourth shape: {title, level, sets:[…]}. collocations-gapfill.json
         uses it, and returning [] for a file full of perfectly good tests
         reads to the student as a quiz with nothing in it. */
      if (Array.isArray(data.sets)) return data.sets;
      return [];
    }

    function siblingGapfillURL(){
      // ../../data/grammar-rules/tenses-data.json -> ...-gapfill.json
      return DATA_URL.replace(/[^/]+\.json$/, m =>
        m.replace(/-(data|rules|complete)\.json$/, '-gapfill.json'));
    }

    /* Set 1, Set 2, Set 3 — blind mixes built from this topic's own sets
       (see /tools/mix-sets.js). Loaded here so no shell page has to list it. */
    function loadMixSets() {
      if (window.MixSets) return Promise.resolve(window.MixSets);
      return new Promise(function (ok) {
        const s = document.createElement('script');
        s.src = '/tools/mix-sets.js?v=2';
        s.onload = function () { ok(window.MixSets || null); };
        s.onerror = function () { ok(null); };
        document.head.appendChild(s);
      });
    }

    async function loadData() {
      try {
        const tried = [];
        let data = null, tests = [];

        for (const url of [DATA_URL, siblingGapfillURL()]) {
          if (tried.includes(url)) continue;
          tried.push(url);
          try {
            const res = await fetch(url, { cache: 'no-store' });
            if (!res.ok) continue;
            const parsed = await res.json();
            const found = testsIn(parsed);
            if (found.length) { data = parsed; tests = found; break; }
            if (!data) data = parsed;
          } catch (e) { /* try the next source */ }
        }

        indexRules(data || {});
        allTests = tests;
        if (!allTests.length) throw new Error('No tests found — checked ' + tried.join(' and '));
        BASE_TESTS = allTests.length;
        /* Blind: no highlighted cue, as in Defuse — spotting which structure
           the sentence needs is the whole point of a mix. */
        const MX = await loadMixSets();
        if (MX) allTests = allTests.concat(MX.build(allTests, 'sentences', {
          seed: DATA_URL,
          strip: function (it) { it.highlightVerb = ''; delete it.keywords; return it; }
        }));

        renderTestSelector();
        loadTest(0);
        /* Framed, the HOST shows the gate over this frame — a second one here
           would give the student two. Opened directly, there is no host, so
           the quiz would drop straight into test 1: the one place left in the
           product that chooses for the student. */
        if (!EMBEDDED) showEntryGate();
      } catch (error) {
        console.error('Error loading data:', error);
        document.getElementById('contentContainer').innerHTML =
          '<div class="error">' +
          '<div style="font-size: 2rem; margin-bottom: 1rem;">⚠️</div>' +
          '<div>The quiz did not load</div>' +
          '<div style="font-size: 0.75rem; margin-top: 0.5rem;">' +
          escapeHtml(error.message) +
          '</div></div>';
      }
    }


    /* ── WHO DRAWS THE TEST TABS ──────────────────────────────────────────
       tenses-rules.html keeps every navigation control in one fixed header,
       so the frame reports its tests upward and the host renders them.

       But this used to hide the local selector for ANY embedding page:

           if (EMBEDDED) { selector.style.display = 'none'; return; }

       The other ten topics are still framed by their ORIGINAL rules pages,
       which never listen for `intuity:tests` and draw nothing. The frame gave
       its tabs away to a host that was not catching them, and the student was
       left with a quiz they could not switch tests in.

       So the host must now ANNOUNCE itself. Default is to draw our own tabs;
       we only surrender them once a host says it will take them. An old host
       stays silent, and the tabs simply stay where they are. */
    const EMBEDDED = window.parent !== window;
    let hostDrawsTabs = false;

    /* THE FRAME IS THE SCROLLER, NOT THE WINDOW.
       gapfill.css gives body height:100% and overflow-y:auto so a flick works
       inside the iframe. window.scrollTo therefore moves nothing: a student
       who checked at the bottom of item ten stayed at the bottom, with the
       modal's corner close off screen. Scroll the element that scrolls. */
    function scrollFrameTop() {
      const el = document.scrollingElement || document.body;
      try { el.scrollTo({ top: 0, behavior: 'smooth' }); }
      catch (e) { el.scrollTop = 0; }
    }

    /* ─────────── remembered scores ───────────
       Practice has always shown a completed set's score in its tab label and
       the quiz never did, so the two halves of the same header disagreed
       about whether a set was done. Keyed by data file, because this engine
       runs every topic and a score from Conditionals must not label a set in
       Tenses. */
    const SCORE_KEY = 'intuity_quiz_scores_' + (window.QUIZ_DATA || 'unknown');
    let quizScores = {};
    try { quizScores = JSON.parse(localStorage.getItem(SCORE_KEY) || '{}'); }
    catch (e) { quizScores = {}; }
    function saveScores() {
      try { localStorage.setItem(SCORE_KEY, JSON.stringify(quizScores)); }
      catch (e) {}
    }
    function labelFor(test, index) {
      const s = quizScores['test' + index];
      return s ? test.title + ' (' + s.percentage + '%)' : test.title;
    }

    function publishTests() {
      if (!EMBEDDED) return;
      parent.postMessage({
        intuity: 'tests',
        mode: 'quiz',          /* the host keeps one list per mode */
        titles: allTests.map(labelFor),
        active: currentTest
      }, '*');
    }

    window.addEventListener('message', function (e) {
      if (!e.data) return;
      if (e.data.intuity === 'setTest') loadTest(e.data.index);
      /* A host that draws the tabs says so. Until it does, we keep ours. */
      if (e.data.intuity === 'hostTabs') {
        if (hostDrawsTabs) return;
        hostDrawsTabs = true;
        renderTestSelector();
      }
    });

    function renderTestSelector() {
      publishTests();
      const selector = document.getElementById('testSelector');
      if (!selector) return;
      if (EMBEDDED && hostDrawsTabs) { selector.style.display = 'none'; return; }
      selector.style.display = '';
      selector.innerHTML = '';

      allTests.forEach(function (test, index) {
        const btn = document.createElement('button');
        btn.className = 'test-btn' + (index === currentTest ? ' active' : '');
        btn.textContent = labelFor(test, index);
        btn.onclick = () => loadTest(index);
        selector.appendChild(btn);
      });
    }


    /* ─────────── the entry gate (standalone only) ───────────
       Built here rather than in eleven quiz shells, so every topic gets it
       from one place — the same reason the engine itself lives here. The CSS
       is the shell's .sheet-gate, already loaded. */
    function showEntryGate() {
      if (document.getElementById('quizEntryGate')) return;
      const gate = document.createElement('div');
      gate.id = 'quizEntryGate';
      gate.className = 'sheet-gate open gate-standalone';
      gate.innerHTML =
        '<div class="gate-mark pend-hang"><div class="pend-dial"><span>?</span></div></div>' +
        '<div class="gate-head">Gap-fill</div>' +
        '<div class="gate-sub">Pick a set to begin. You can switch at any time ' +
        'once you have started.</div>' +
        '<div class="gate-list">' +
          allTests.map(function (t, i) {
            return '<button class="gate-pick" type="button" data-i="' + i + '">' +
                   escapeHtml(t.title) + '</button>';
          }).join('') +
        '</div>';
      document.body.appendChild(gate);
      gate.querySelectorAll('.gate-pick').forEach(function (b) {
        b.addEventListener('click', function () {
          loadTest(+b.dataset.i);
          gate.classList.remove('open');
          /* removed, not hidden: reopening is a page load, and a dead overlay
             left in the DOM is one more thing to trip over later */
          setTimeout(function () { gate.remove(); }, 200);
        });
      });
    }

    /* DRAFTS (29 Nov 2026, the blueprint's open issue): switching to another set used to
       wipe what a pupil had typed, with no warning. Unsubmitted answers now wait, per set,
       until he comes back (this visit only); a checked set starts afresh, as before. */
    const drafts = {};
    function loadTest(index) {
      if (allTests[currentTest] && !isChecked && Object.keys(userAnswers).length) drafts[currentTest] = Object.assign({}, userAnswers);
      else delete drafts[currentTest];
      currentTest = index;
      userAnswers = drafts[index] ? Object.assign({}, drafts[index]) : {};
      isChecked = false;
      retryRound = false; firstWrong = new Set(); retryNote(0);
      renderTestSelector();
      renderTest();
      updateProgressInfo();
    }

    function updateProgressInfo() {
      const test = allTests[currentTest];

      document.getElementById('progressInfo').style.display = 'flex';
      /* An instruction, not just a count: a student arriving cold otherwise
         sees ten sentences and some underlines with nothing telling them what
         to do. The tally follows it. */
      document.getElementById('progressText').innerHTML =
        '<span class="quiz-instruction">Write the missing words</span>' +
        (countAnswered() ? '<span class="quiz-tally">' + countAnswered() + '/' +
        test.sentences.length + '</span>' : '');   /* no 0/10 before the first answer (27 Nov 2026) */

      const dots = document.getElementById('progressDots');
      dots.innerHTML = '';
      if (!countAnswered()) return;   /* and no row of empty dots */

      test.sentences.forEach(function (item, idx) {
        const dot = document.createElement('div');
        dot.className = 'progress-dot';
        if (isAnswered(item, userAnswers[idx])) dot.classList.add('answered');
        dots.appendChild(dot);
      });
    }

    /* ─────────── rendering ─────────── */

    function inputHtml(cls, id, value, min, handler) {
      const style = 'width: ' + boxWidth(value, min) + 'px;';
      /* has-value lifts the slot from hollow to tile grey: it is marked as
         holding an answer, without touching the colour of the word itself. */
      if (value) cls += ' has-value';
      if (isChecked) {
        return '<input type="text" class="' + cls + '" value="' + escapeHtml(value) +
               '" readonly autocapitalize="none" autocorrect="off" autocomplete="off" spellcheck="false" style="' + style + '" />';
      }
      /* ─────────── no automatic capital ───────────
         A phone keyboard capitalises the first character of a text field
         by default, so a gap falling mid-sentence came back as "She has
         finished" and the student saw their own answer contradict the
         sentence around it. The gap is not the start of a sentence and
         the keyboard cannot know that, so it is told.

         autocorrect and spellcheck go with it: a learner writing "he
         don't" on purpose, or a verb form the phone's dictionary does
         not carry, must not be silently rewritten before it is marked. */
      return '<input type="text" class="' + cls + '" id="' + id + '" value="' +
             escapeHtml(value) + '" oninput="this.classList.toggle(&quot;has-value&quot;, !!this.value); ' +
             handler + '" placeholder="..." autocapitalize="none" autocorrect="off" autocomplete="off" spellcheck="false" style="' +
             style + '" />';
    }

    /* ─────────── warm-up: think first, then see ───────────
       Before a student's FIRST attempt at a set, two items from a different
       set are shown with the gap closed. The student says the answer in their
       head and taps the gap to see it, with the rule that decides it. That is
       elicitation — guess, then notice — at the point where students actually
       start, rather than in Explore, which most of them skip. The items come
       from another set, so nothing in the ten below is given away. */
    function warmupHtml() {
      /* 28 Nov 2026 (the owner): no warm-up, "one more tapping and reading that prevents
         immediate focus". The set's first sentence is the first thing a pupil sees. */
      return '';
      if (isChecked || quizScores['test' + currentTest] || allTests.length < 2) return '';
      /* A mix is the test of choosing; a warm-up would choose for them. */
      if (allTests[currentTest].mix) return '';
      /* From the next set, except the last of the topic's own sets, which
         borrows from the one before it: "Mixed conditionals" was being warmed
         up with zero-conditional sentences from the start of the list. */
      const base = BASE_TESTS || allTests.length;
      const from = allTests[currentTest + 1 < base ? currentTest + 1 : Math.max(0, currentTest - 1)];
      const picks = (from.sentences || []).filter(function (it) { return parseSentence(it) && it.answer; }).slice(0, 2);
      if (!picks.length) return '';
      /* one line, not three (27 Nov 2026): the first gap of the ten comes into view at once */
      let h = '<div class="warmup"><div class="wu-kick">Warm-up · say it in your head, then tap ?</div>';
      picks.forEach(function (item, k) {
        const p = parseSentence(item);
        const gap = '<button type="button" class="wu-gap" data-k="' + k + '" aria-label="Show the answer">?</button>';
        h += '<div class="wu-item">' + escapeHtml(p.pre) + gap +
             (p.blanks === 2 ? escapeHtml(p.mid) + gap : '') +
             (p.hint ? ' <span class="verb-hint">[' + escapeHtml(p.hint) + ']</span>' : '') +
             escapeHtml(p.post) +
             '<div class="wu-reveal" data-k="' + k + '" hidden><b>' + escapeHtml(item.answer) + '</b>' +
             ruleNoteHtml(item) + '</div></div>';
      });
      return h + '</div>';
    }
    document.addEventListener('click', function (e) {
      const g = e.target.closest && e.target.closest('.wu-gap');
      if (!g) return;
      const r = document.querySelector('.wu-reveal[data-k="' + g.dataset.k + '"]');
      if (r) r.hidden = false;
      document.querySelectorAll('.wu-gap[data-k="' + g.dataset.k + '"]').forEach(function (b) { b.classList.add('shown'); b.textContent = '✓'; });
    });
    (function () {
      const st = document.createElement('style');
      st.textContent =
        '.warmup{margin:0 0 1rem;padding:.7rem .9rem .4rem;background:var(--card,#FAF8F5);border:1px solid var(--rule,rgba(20,17,14,.12));border-radius:6px}' +
        '.wu-kick{font:600 .6875rem/1.3 var(--f-mono,ui-monospace,monospace);letter-spacing:.1em;text-transform:uppercase;color:var(--caramel,#A9774A);margin-bottom:.35rem}' +
        '.wu-sub{font-size:.85rem;color:var(--quiet,#5C5852);margin:.45rem 0 .8rem}' +
        '.wu-item{font-family:var(--f-serif,"Newsreader",Georgia,serif);font-size:1rem;line-height:1.6;padding:.35rem 0;border-top:1px solid var(--rule,rgba(20,17,14,.08))}' +
        '.wu-gap{display:inline-flex;align-items:center;justify-content:center;min-width:3.2rem;height:1.9rem;margin:0 .25rem;vertical-align:baseline;' +
          'border:1.5px dashed var(--caramel,#A9774A);border-radius:4px;background:transparent;color:var(--caramel,#A9774A);font:600 .95rem/1 var(--f-body,system-ui);cursor:pointer}' +
        '.wu-gap.shown{border-style:solid;background:var(--caramel,#A9774A);color:#fff}' +
        '.wu-reveal{font-family:var(--f-body,system-ui);font-size:.9rem;line-height:1.45;margin-top:.35rem;padding-left:.6rem;border-left:2px solid var(--caramel,#A9774A)}' +
        '.wu-reveal b{font-weight:700;margin-right:.4rem}' +
        '.wu-go{font-size:.85rem;color:var(--quiet,#5C5852);margin-top:.7rem}';
      document.head.appendChild(st);
    })();

    function renderTest() {
      const test = allTests[currentTest];
      let html = warmupHtml() + '<div class="sentences">';

      test.sentences.forEach(function (item, idx) {
        const parsed = parseSentence(item);
        const value = userAnswers[idx] || '';
        const numClass = isAnswered(item, value) ? 'question-number answered' : 'question-number';

        html += '<div class="sentence-row">';
        html += '<div class="' + numClass + '">' + (idx + 1) + '</div>';
        html += '<div class="sentence-text">';

        if (!parsed) {
          html += '<span class="malformed">Item ' + escapeHtml(item.id || idx + 1) +
                  ' has no readable gap — check its "text" field.</span></div></div>';
          return;
        }

        const correct = isChecked ? isAnswerCorrect(item, value) : false;
        const cls = isChecked
          ? 'answer-input ' + (correct ? 'correct' : 'incorrect')
          : 'answer-input';

        if (parsed.blanks === 2) {
          const parts = value.split('/');
          const first = (parts[0] || '').trim();
          const second = (parts[1] || '').trim();
          const seg = highlightSegments([parsed.pre, parsed.mid, parsed.post], cuesOf(item));

          html += seg[0];
          html += inputHtml(cls, 'input-' + idx + '-1', first, 60, 'handleTwoBlankInput(' + idx + ')');
          html += seg[1];
          html += inputHtml(cls, 'input-' + idx + '-2', second, 60, 'handleTwoBlankInput(' + idx + ')');
          if (isChecked && !correct) {
            html += '<span class="correct-answer">' + escapeHtml(item.answer) + '</span>';
          }
          if (parsed.hint) html += ' <span class="verb-hint">[' + escapeHtml(parsed.hint) + ']</span>';
          html += seg[2];
        } else {
          const seg = highlightSegments([parsed.pre, parsed.post], cuesOf(item));

          html += seg[0];
          html += inputHtml(cls, 'input-' + idx + '-1', value, 80, 'handleInput(' + idx + ')');
          if (isChecked && !correct) {
            html += '<span class="correct-answer">' + escapeHtml(item.answer) + '</span>';
          }
          if (parsed.hint) {
            html += ' <span class="verb-hint">[' + escapeHtml(parsed.hint) + ']</span>';
          }
          html += seg[1];
        }

        if (item.helper) {
          html += ' <span class="helper-word">[' + escapeHtml(item.helper) + ']</span>';
        }

        if (isChecked && !correct) html += ruleNoteHtml(item);

        html += '</div></div>';
      });

      html += '</div>';
      /* The footer lives in its own container so it can be updated while the
         student types — without rebuilding, and destroying, the input they
         are typing into. */
      html += '<div id="quizFooter"></div>';

      document.getElementById('contentContainer').innerHTML = html;
      updateFooter();
    }

    function updateFooter() {
      const foot = document.getElementById('quizFooter');
      if (!foot) return;

      /* THE BAR FROM THE FIRST ANSWER (29 Nov 2026, the blueprint's open issue): it used to
         appear only at 100%, so a skipped sentence left no Submit and no reason why. Now, as in
         Use of English and Reading, it shows from the first answer and reads "2 to go" until
         every sentence has one (nothing before the first answer). */
      const total = allTests[currentTest].sentences.length, done = countAnswered();
      if (!done) { foot.innerHTML = ''; return; }
      if (done < total && !isChecked) {
        foot.innerHTML = '<div class="footer visible">' +
          '<button class="secondary" onclick="clearAnswers()">Clear</button>' +
          '<button class="primary" disabled aria-disabled="true">' + (total - done) + ' to go</button></div>';
        return;
      }

      foot.innerHTML = '<div class="footer visible">' +
        '<button class="secondary" onclick="clearAnswers()" ' +
        (isChecked ? 'disabled' : '') + '>Clear</button>' +
        (isChecked
          ? '<button class="results" onclick="showModal()">View Results</button>'
          : '<button class="primary" onclick="checkAnswers()">Submit</button>') +
        '</div>';
    }

    /* ─────────── input ─────────── */

    function handleInput(idx) {
      const input = document.getElementById('input-' + idx + '-1');
      userAnswers[idx] = input.value;
      /* Grow the box with the answer, but never rebuild the page: rebuilding
         replaces this very input and the student loses focus mid-word. */
      input.style.width = boxWidth(input.value, 80) + 'px';
      updateProgressInfo();
      updateFooter();
    }

    function handleTwoBlankInput(idx) {
      const first = document.getElementById('input-' + idx + '-1');
      const second = document.getElementById('input-' + idx + '-2');

      first.style.width = boxWidth(first.value, 76) + 'px';
      second.style.width = boxWidth(second.value, 76) + 'px';

      userAnswers[idx] = first.value.trim() + ' / ' + second.value.trim();
      updateProgressInfo();
      updateFooter();
    }


    /* ── ONE MORE TRY (3 Nov 2026) ───────────────────────────────────────────
       The first Check no longer hands over the answers. Right ones lock green;
       wrong ones stay open, marked, for one more attempt; the second Check
       reveals everything with the rules. Being prompted to self-correct teaches
       more than being given the form (Ammar & Spada 2006, in the audit). A
       mistake still counts as a mistake: the review deck gets the first try. */
    var RETRY_CSS = '.answer-input.retry:not(.correct):not(.incorrect){background:#FBEFE4 !important;box-shadow:inset 0 0 0 2px #C2956E !important;color:var(--poster-ink,#14110E) !important}' +
      '#retryNote{display:block;margin:.2rem 0 .9rem;background:#14110E;color:#FBF8F3;border-radius:999px;padding:.6rem 1.1rem;' +
      'font:600 .84rem/1.35 Geist,system-ui,sans-serif;text-align:center}';
    function retryNote(n) {
      if (!document.getElementById('retryCss')) { var st = document.createElement('style'); st.id = 'retryCss'; st.textContent = RETRY_CSS; document.head.appendChild(st); }
      var el = document.getElementById('retryNote');
      if (!n) { if (el) el.remove(); return; }
      /* in line, just above the first answer to fix, so it never covers a sentence */
  var first = document.querySelector('.answer-input.retry'), row = first && first.closest('.sentence-row');
  if (!el) { el = document.createElement('div'); el.id = 'retryNote'; el.setAttribute('role', 'status'); }
  if (row && row.parentNode) row.parentNode.insertBefore(el, row); else document.body.appendChild(el);
      el.textContent = n + (n === 1 ? ' answer needs' : ' answers need') + ' another look. Try once more, then Check again.';
    }
    
    /* ─────────── scoring ─────────── */

    function checkAnswers() {
      const test = allTests[currentTest];
      const total = test.sentences.length;
      let correct = 0;
      if (!isChecked && !retryRound) {
        const wrong = [];
        test.sentences.forEach(function (item, idx) {
          const v = userAnswers[idx];
          if (String(v || '').replace(/[\s\/]/g, '') && !isAnswerCorrect(item, v)) wrong.push(idx);
        });
        if (wrong.length) {
          retryRound = true; firstWrong = new Set(wrong);
          test.sentences.forEach(function (item, idx) {
            ['-1', '-2'].forEach(function (k) {
              const inp = document.getElementById('input-' + idx + k); if (!inp) return;
              if (firstWrong.has(idx)) inp.classList.add('retry');
              else if (isAnswerCorrect(item, userAnswers[idx])) { inp.classList.add('correct'); inp.readOnly = true; }
            });
          });
          retryNote(wrong.length);
          try { if (window.CheckReward) CheckReward.ticks(test.sentences.map(function (item, idx) { return !firstWrong.has(idx) && isAnswerCorrect(item, userAnswers[idx]) ? document.getElementById('input-' + idx + '-1') : null; })); } catch (e) {}
          const first = document.querySelector('.answer-input.retry');
          if (first) { first.scrollIntoView({ behavior: 'smooth', block: 'center' }); setTimeout(function () { try { first.focus({ preventScroll: true }); first.select(); } catch (e) {} }, 350); }
          return;
        }
      }
      retryNote(0);

      test.sentences.forEach(function (item, idx) {
        const ok = isAnswerCorrect(item, userAnswers[idx]);
        if (ok) correct++;
        try {
          /* a blank is not an answer: it must not become a review card */
          if (!ok && !String(userAnswers[idx] || '').replace(/[\s\/]/g, '')) throw 0;
          if (window.Be2 && Be2.answer) Be2.answer(window.QUIZ_DATA || 'grammar', {
            id: (item.id || ('t' + currentTest + '-' + idx)), prompt: item.text, answer: item.answer,
            given: userAnswers[idx] || '', correct: ok && !firstWrong.has(idx), rule: item.rule || '', accept: acceptedAnswers(item),
            href: (EMBEDDED ? document.referrer || location.pathname : location.pathname) });
        } catch (e) {}
      });

      isChecked = true;
      renderTest();

      /* 11 Nov 2026: the Check is the reward (tools/check-reward.js) */
      var crLine = '';
      try { if (window.CheckReward) crLine = CheckReward.play({
        els: test.sentences.map(function (_, i) { return document.getElementById('input-' + i + '-1') || document.getElementById('input-' + i); }),
        ok: test.sentences.map(function (it, i) { return isAnswerCorrect(it, userAnswers[i]); }),
        first: test.sentences.map(function (_, i) { return !firstWrong.has(i); }),
        dots: document.querySelector('.progress-dots, #progressDots, .dots'),
        score: correct, total: total, key: 'gapfill.' + (window.QUIZ_DATA || location.pathname) + '.' + currentTest,
        at: document.getElementById('scoreNumber') }); } catch (e) {}

      document.getElementById('modalSubtitle').textContent = test.title;
      document.getElementById('scoreNumber').textContent = correct + '/' + total;
      document.getElementById('scoreLabel').textContent =
        Math.round((correct / total) * 100) + '% Correct' +
        (firstWrong.size ? ' \u00b7 ' + (total - firstWrong.size - test.sentences.filter(function (it, i) { return !firstWrong.has(i) && !isAnswerCorrect(it, userAnswers[i]); }).length) + ' right first time' : '');
      var crEl = document.getElementById('crLine');
      if (!crEl) { crEl = document.createElement('span'); crEl.id = 'crLine'; crEl.className = 'cr-line'; document.getElementById('scoreLabel').insertAdjacentElement('afterend', crEl); }
      crEl.innerHTML = crLine;

      document.getElementById('nextTestBtn').style.display =
        currentTest < allTests.length - 1 ? 'block' : 'none';

      quizScores['test' + currentTest] = {
        correct: correct, total: total,
        percentage: Math.round((correct / total) * 100),
        timestamp: new Date().toISOString()
      };
      saveScores();
      renderTestSelector();   /* redraws our tabs and republishes to the host */

      showModal();
    }

    function clearAnswers() {
      if (isChecked) return;
      if (confirm('Clear all answers?')) {
        userAnswers = {};
        renderTest();
        updateProgressInfo();
      }
    }

    function showModal() {
      document.getElementById('scoreModal').classList.add('active');
      /* The modal is position:fixed inside an IFRAME, so it is fixed to the
         frame's box — which can sit partly below the fold on the host page.
         Ask the host to bring the frame into view; hosts that do not listen
         are unaffected, and the overlay is top-aligned and scrollable so the
         close control is reachable either way. */
      if (EMBEDDED) {
        try { parent.postMessage({ intuity: 'modalOpen', mode: 'quiz' }, '*'); } catch (e) {}
      }
      /* If the frame itself is scrolled down, bring the top into view so the
         modal's corner close is on screen. */
      scrollFrameTop();
    }

    function closeModal() {
      document.getElementById('scoreModal').classList.remove('active');
    }

    function nextTest() {
      closeModal();
      if (currentTest < allTests.length - 1) loadTest(currentTest + 1);
    }

    document.getElementById('scoreModal').addEventListener('click', function (e) {
      if (e.target === this) closeModal();
    });
    /* Escape is the exit of last resort, and the only one available on a
       projector where nobody is near the corner of the screen. */
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeModal();
    });

    window.addEventListener('load', loadData);

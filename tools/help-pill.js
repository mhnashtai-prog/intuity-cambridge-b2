/* THE HELP PILL (27 Nov 2026, the owner: "a new pill labelled Help for many pages").
   One pill, one corner, every page that has help written for it: bottom right, just above the page's
   own footer or bar. A tap opens the help as a FiveCard (what the page is for · three ways to use it ·
   one tip); nothing ever opens by itself. Pages with nothing written here show no pill, and the full
   tests never do (their Instructions are their help). Loaded by /tools/be2-brand.js.

   To add help for a page: one entry in HELP — a test on the path (and query), then
   { task, open, how:[three lines], tip }. Criticism-free words only.                            */
(function () {
  if (window.__helpPill) return; window.__helpPill = true;
  var L = location, P = L.pathname, Q = L.search;
  if (/\/full-test\//.test(P) || /\/index\.html$|^\/$/.test(P)) return;

  var HELP = [
    [/\/writing\/ready\.html/, { label: 'Progress test', task: 'A test of every part of the text',
      open: 'Opening sentences, your aim, topic sentences, linkers, the conclusion and word choice, scored at the end. Some questions you choose, some you type, some you put in order.',
      how: ['Answer every question; nothing is shown until you Submit. Typed linkers: any one that does the same job counts.',
            'Read your result: each part says how many you got, and Fix next opens the stop that practises it.',
            'Go through the review: every option says what it does, so a not yet teaches you something.'],
      tip: 'Take it before 06 Write. Ready means you know the parts; writing puts them together.' }],
    [/\/writing\/revision\.html/, { label: 'Revision', task: 'Ten cards for one task',
      open: 'Ten sentences from real answers, one at a time: send each card to its side before its fuse burns out.',
      how: ['The title asks this card\u2019s question, and it can change from card to card: read it before you swipe.',
            'Swipe the card left or right, or tap the side under it.',
            'A Not yet stays on the card with the reason: read it, then tap to go on.'],
      tip: 'Before you swipe, find the words that give it away. After your answer, they turn bold.' }],
    [/\/writing\/samples\.html/, { label: 'Samples', task: 'Every text, one at a time',
      open: 'Whole answers to read: Answer A, built from the plan, then Answers B, C and D.',
      how: ['Read Answer A first, then B: what do they do the same way?',
            'Tap Question to see what the text answers, then find each point in the text.',
            'Key phrases marks the useful language; tap it off to read the text plain.'],
      tip: 'Pick one marked expression in each text and use it in your own.' }],
    [/\/use-of-english\/multiple-choice\/multiple-choice-texts/, { label: 'Part 1', task: 'Multiple-choice cloze',
      open: 'A text with 8 gaps and four words for each. On the exam it is Part 1 of Reading and Use of English.',
      how: ['Read the whole text once before you choose.',
            'Look just after the gap: a preposition or a pattern often decides the word.',
            'Say the sentence with your word in your head. If it sounds odd, try another.'],
      tip: 'Learn and Drill, in the footer, teach the word groups this Part tests.' }],
    [/\/use-of-english\/gap-fill\/gap-fill/, { label: 'Part 2', task: 'Open cloze',
      open: '8 gaps and no options: each gap needs one word, usually a small grammar word.',
      how: ['Gap 0 is done for you. It shows the kind of word the text wants.',
            'Ask what is missing: an article, a preposition, a pronoun, an auxiliary, a linker?',
            'Hint shows the first letter when you are stuck.'],
      tip: 'After Submit, Key fills every gap, so you can read the text through.' }],
    [/\/use-of-english\/word-formation\/word-formation/, { label: 'Part 3', task: 'Word formation',
      open: '8 gaps. Change the word in capitals so it fits the sentence.',
      how: ['Decide the word class first: noun, verb, adjective or adverb?',
            'Check whether it needs a plural, a negative (un-, im-, dis-) or a new ending.',
            'Spelling counts: read your word letter by letter.'],
      tip: 'Learn has the word families, with their prefixes and suffixes.' }],
    [/\/use-of-english\/word-transformation\/word-transformation/, { label: 'Part 4', task: 'Key word transformation',
      open: '6 sentences. Rewrite each one with the key word, in two to five words, so it means the same.',
      how: ['Never change the key word.',
            'Count your words: a contraction counts as two (don’t = do not).',
            'Each answer has two halves, a mark each: one half right still earns a mark.'],
      tip: 'Drill brings back the transformations you are still learning, first.' }],
    [/\/use-of-english\/.+\/(master-part\d|word-families)/, { label: 'Learn · Drill', task: 'The words this Part tests',
      open: 'The items this Part of the exam tests most, a few at a time.',
      how: ['The row at the top picks a group: collocations, prepositions, phrasal verbs…',
            'All shows a whole set; One at a time asks one sentence at a time.',
            'What you are still learning comes back first.'],
      tip: 'Practise, in the footer, takes you back to the exam text.' }],
    [/\/reading\/reading-lab\.html.*mode=learn/, { label: 'Learn', task: 'The method, card by card',
      open: 'How to do this Part, then one card for each kind of question, each on a real piece of text.',
      how: ['The first card is the method: three steps.',
            'Swipe or tap \u203A for the next card.',
            'The marked words show where the answer is, and why.'],
      tip: 'The examples come from texts you have done, so nothing new is given away.' }],
    [/\/reading\/reading-lab\.html.*mode=game/, { label: 'Game', task: '60 seconds',
      open: 'The same skill against the clock.',
      how: ['Tap Start when you are ready.',
            'A first try scores 2, a second try 1.',
            'Three first tries in a row make a run.'],
      tip: 'Beat your own best: it is kept on this phone.' }],
    [/\/reading\/reading-lab\.html/, { label: 'Drill', task: 'Five chunks',
      open: 'Five short pieces of the texts you have done, each with one question.',
      how: ['Part 5: tap the sentence that answers it, then choose.',
            'Parts 6 and 7: choose between the right one and a tempting one.',
            'After each, the evidence lights up with its reason.'],
      tip: 'Pick a skill in the top row to practise just that kind.' }],
    [/\/reading\/.*reading-part5/, { label: 'Part 5', task: 'Multiple choice',
      open: 'A long text and 6 questions, four options each.',
      how: ['Read the question first, then find its place in the text.',
            'The right option says the same thing in other words.',
            'Text | Questions switches pages; each keeps your place.'],
      tip: 'After you hand in, every answer shows its evidence in the text.' }],
    [/\/reading\/.*reading-part6/, { label: 'Part 6', task: 'Gapped text',
      open: 'A text with 6 sentences taken out, and one extra sentence that fits nowhere.',
      how: ['Read the whole text first, for the gist.',
            'Tap a gap, then choose a sentence. Check the sentence before and after.',
            'Look for links: this, they, however, a repeated idea.'],
      tip: 'One sentence is left over. Do not force it.' }],
    [/\/reading\/.*reading-part7/, { label: 'Part 7', task: 'Multiple matching',
      open: '10 statements and a few texts or sections. Match each statement to one.',
      how: ['Read the statements first and note the key idea of each.',
            'Read the sections one at a time, matching as you go.',
            'A section can match more than one statement.'],
      tip: 'The text says the same idea in other words, rarely the same words.' }],
    [/\/speaking\/test\.html/, { label: 'Speaking', task: 'Practise with Maya',
      open: 'Maya, the examiner, asks the questions of this Part. You answer out loud.',
      how: ['Listen plays the whole Part: Maya asks, Tomás and Beatriz answer.',
            'Speak is your go: Maya asks, then the clock runs for you. Tap when you finish.',
            'Build your answer in stages: the tags (React, Respond, Develop) show the way.'],
      tip: 'Somewhere private is best, but a whisper works too. Maya won’t mind.' }],
    /* 28 Nov 2026, the Rules blueprint: Conditionals first */
    [/\/grammar-rules\/conditionals-rules\.html/, { label: 'Grammar', task: 'Rules · Practice · Games',
      open: 'One grammar topic: the rules to look up, then plenty to do.',
      how: ['Rules: tap Explore on a set for its cards; swipe or tap › to walk them.',
            'Practice has Gap-fill and Rewrite. Pick a set to start.',
            'Games has the two Challenges and Defuse. After a Not yet, Why? opens the rule.'],
      tip: 'Go straight to Practice if you like; the Rules are there when you are stuck.' }],
    [/\/grammar-rules\/[a-z-]+-rules\.html/, { label: 'Grammar', task: 'Rules · Practice · Games',
      open: 'One grammar topic: the rules to look up, then plenty to do.',
      how: ['Rules: tap Explore on a set for its cards; swipe or tap › to walk them.',
            'Practice has Gap-fill and Rewrite. Pick a set to start.',
            'Games has the two Challenges and Defuse, where the clock starts when you pick a set.'],
      tip: 'Go straight to Practice if you like; the Rules are there when you are stuck.' }],
    [/\/grammar-rules\/tenses-defuse/, { label: 'Games', task: 'Defuse',
      open: 'Cut the right wire for each sentence before the clock runs out.',
      how: ['Pick a set to start. 90s is the default round.',
            'Each right cut defuses a sentence; a run of them scores more.',
            'A sentence not yet right shows its answer and comes back later.'],
      tip: 'Practice has no clock, for when you want time to think.' }],
    [/\/grammar-rules\/past-modal-game/, { label: 'Games', task: 'Odd one out',
      open: 'Three sentences make sense in the situation; one doesn’t. Tap the one that doesn’t fit.',
      how: ['Read the situation first: what happened, and what is being said about it?',
            'Ask what each modal does: a guess (must, might, can’t have) or a comment (should have).',
            'A first-try answer scores most, and a run of them scores more.'],
      tip: 'The odd one is usually right in its grammar but wrong in its meaning.' }],
    [/\/challenge\/challenge\.html/, { label: 'Challenge', task: 'The board',
      open: 'A board of questions from this topic, against the clock.',
      how: ['Tap any tile to answer it.',
            'A first try scores most.',
            'Clear the board for your personal best.'],
      tip: 'A question not yet right shows its answer, so you learn it for next time.' }],
    [/\/challenge\/boardgame\.html/, { label: 'Challenge', task: 'The game',
      open: 'Two games on this topic: The Question and Noughts & Crosses.',
      how: ['Choose a game at the top.',
            'Answer to claim a square.',
            'New board starts again with fresh questions.'],
      tip: 'Play a friend on the same phone: take turns.' }],
    [/\/similar-words\/(vocabulary|topic-vocabulary|academic-vocabulary)\.html/, { label: 'Vocabulary', task: 'Gap-fill',
      open: 'Words that look alike or mean nearly the same. Choose the one that fits.',
      how: ['Each set gives its words at the top; every word fits one gap.',
            'Tap a word, then a gap, or type it.',
            'Check marks the set; what is not yet right shows its answer.'],
      tip: 'Challenge 1, Challenge 2 and Defuse play the same words as games.' }],
    [/\/writing\/.+-model\.html/, { label: 'Writing', task: 'The model',
      open: 'A model answer for this task: start here.',
      how: ['Read the model once, top to bottom.',
            'Notice how each paragraph opens: you can reuse those phrases.',
            'The track above the footer goes from the Question to Write it, step by step.'],
      tip: 'Watch plays a short clip on what this task is.' }],
    [/\/writing\/dictation\.html/, { label: 'Writing', task: 'Dictation for two',
      open: 'Two phones, one text. You take turns: one reads a paragraph aloud, the other writes it. Then each phone checks its own writing.',
      how: ['Choose the same task, text and part on both phones; one of you is A, the other B.',
            'Reader: read the lit sentence at normal speed, twice at most, then tap on.',
            'Writer: write every word you hear; fix what you can before you check.'],
      tip: 'Swap who starts and do the same text again: you will hear the paragraphs you wrote last time.' }],
    [/\/writing\/practice\.html/, { label: 'Writing', task: 'Exercises',
      open: 'Short exercises on the phrases that build this task.',
      how: ['Choose an exercise in the row at the top.',
            'Full, Intro, Body or End practises the whole text or one part of it.',
            'A phrase not yet right comes back later.'],
      tip: 'Gap-fill, beside Exercises, asks for the phrases from memory, five a card.' }]
  ];
  var H = null;
  for (var i = 0; i < HELP.length; i++) if (HELP[i][0].test(P + Q)) { H = HELP[i][1]; break; }
  if (!H) return;

  function need(tag, attr, url, ok) {
    if (document.querySelector(tag + '[' + attr + '*="' + url.split('?')[0] + '"]')) return ok && ok();
    var el = document.createElement(tag); el[attr] = url;
    if (tag === 'link') el.rel = 'stylesheet'; else el.onload = ok;
    (document.head || document.documentElement).appendChild(el);
  }
  need('link', 'href', '/tools/five-card.css?v=7');

  var css =
    /* 1 Dec 2026 (owner: "please", after a pupil's-eye check: the plain cream pill sat among the answer chips and read as one more answer):
       a small dark ? badge before the word marks it as a control, never an option */
    '.hp-pill{position:fixed;right:12px;z-index:999;display:inline-flex;align-items:center;gap:.45em;font:600 .8125rem/1 Geist,system-ui,sans-serif;color:#14110E;background:#FAF8F5;' +
      'border:0;border-radius:999px;padding:.5rem .9rem .5rem .5rem;box-shadow:0 2px 10px rgba(20,17,14,.14),0 0 0 1px rgba(20,17,14,.05);cursor:pointer;' +
      '-webkit-tap-highlight-color:transparent;transition:bottom .2s,opacity .2s,transform .2s}' +
    /* 29 Nov 2026 (two experts' second walk-through: Help covered the words he was reading): it tucks away
       while he scrolls down through a text, and comes back when he scrolls up or reaches either end */
    '.hp-pill.hp-tuck{opacity:0;transform:translateY(14px);pointer-events:none}' +
    '.hp-pill.hp-cover{opacity:0;pointer-events:none}' +
    '.hp-pill:focus-visible{outline:2px solid #C2956E;outline-offset:2px}' +
    /* 29 Nov 2026: a round in focus mode (Defuse, Forge: body.playing) has no room for Help; it is back at the summary */
    'body.playing .hp-pill{display:none!important}' +
    '.hp-q{display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:#14110E;color:#FAF8F5;font:700 11px/1 Geist,system-ui,sans-serif}' +
    '.hp-ov{position:fixed;inset:0;z-index:1000;background:rgba(20,17,14,.32);display:flex;align-items:flex-end;justify-content:center}' +
    '.hp-ov[hidden]{display:none}' +
    '.hp-sheet{width:min(560px,100%);max-height:86vh;overflow:auto;background:#F3F1ED;border-radius:18px 18px 0 0;' +
      'padding:1.1rem 1rem calc(1rem + env(safe-area-inset-bottom));box-shadow:0 -8px 30px rgba(20,17,14,.2)}' +
    '.hp-sheet .fc-card{display:block}' +
    '.hp-go{display:block;margin:1rem auto 0;font:700 .6875rem/1 Geist,system-ui,sans-serif;letter-spacing:.11em;text-transform:uppercase;' +
      'color:#F6F3EE;background:#14110E;border:0;border-radius:999px;padding:.85rem 1.6rem;cursor:pointer}' +
    '@media(min-width:700px){.hp-ov{align-items:center}.hp-sheet{border-radius:18px}}';
  var st = document.createElement('style'); st.textContent = css; (document.head || document.documentElement).appendChild(st);

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function cardHTML() {
    var spec = { label: H.label, task: H.task, roles: ['For', 'How', 'Tip'], open: [esc(H.open)],
                 body: H.how.map(function (t) { return { html: esc(t) }; }), close: [esc(H.tip)] };
    if (window.FiveCard && FiveCard.card) return FiveCard.card(spec);
    return '<div class="fc-card"><b>' + esc(H.task) + '</b><p>' + esc(H.open) + '</p><ul>' +
      H.how.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul><p>' + esc(H.tip) + '</p></div>';
  }

  function start() {
    /* a page's own Help button (Open cloze, Key word transformation) gives way to this one */
    [].forEach.call(document.querySelectorAll('.help-link'), function (b) { b.style.display = 'none'; });
    var pill = document.createElement('button'); pill.type = 'button'; pill.className = 'hp-pill'; pill.innerHTML = '<span class="hp-q" aria-hidden="true">?</span>Help'; pill.setAttribute('aria-label', 'Help');
    pill.setAttribute('aria-haspopup', 'dialog');
    var ov = document.createElement('div'); ov.className = 'hp-ov'; ov.hidden = true;
    ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true'); ov.setAttribute('aria-label', 'Help: ' + H.task);
    document.body.appendChild(pill); document.body.appendChild(ov);
    function open() {
      need('script', 'src', '/tools/five-card.js?v=7', function () {
        ov.innerHTML = '<div class="hp-sheet">' + cardHTML() + '<button type="button" class="hp-go">Got it</button></div>';
        ov.hidden = false; ov.querySelector('.hp-go').focus();
      });
    }
    function close() { ov.hidden = true; pill.focus(); }
    pill.onclick = open;
    ov.addEventListener('click', function (e) { if (e.target === ov || e.target.closest('.hp-go')) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !ov.hidden) close(); });

    /* sit just above whatever bars the page keeps at the bottom (footers, Submit bars, the track) */
    function place() {
      var vh = window.innerHeight, top = vh;
      [].forEach.call(document.body.querySelectorAll('body *'), function (el) {
        if (el === pill || el.closest('.hp-ov')) return;
        var cs = getComputedStyle(el);
        if (cs.position !== 'fixed' && cs.position !== 'sticky') return;
        if (cs.display === 'none' || cs.visibility === 'hidden') return;
        var r = el.getBoundingClientRect();
        if (r.width < 160 || r.height < 20 || r.height > vh * 0.45) return;
        /* any bar in the lower half: the footer, and the Submit or Check bars that float just above it */
        if (r.top > vh * 0.5 && r.bottom > vh * 0.6 && r.top < top) top = r.top;
      });
      pill.style.bottom = Math.max(12, vh - top + 10) + 'px';
      /* 28 Nov 2026 (a pupil's-eye audit): Help is about the page, so it steps aside while a results card or other dialog is open over it */
      var dlg = [].some.call(document.querySelectorAll('[role=dialog],[aria-modal=true]'), function (d) {
        if (d.closest('.hp-ov') || d.closest('.ri-veil')) return false;
        var cs = getComputedStyle(d); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.1) return false;
        var r = d.getBoundingClientRect(); return r.width > 200 && r.height > vh * 0.4;
      });
      pill.style.display = dlg ? 'none' : '';
      /* 1 Dec 2026 (an expert's walk of the essay ring: Help sat on the first lines of Samples and on an answer of Am I ready?):
         it never sits on the page's words. Where it would, it steps aside until the spot is clear (the page's end usually is). */
      var pr = pill.getBoundingClientRect(), cov = false;
      if (!dlg && pr.width) {
        pill.style.visibility = 'hidden';
        [[.15, .5], [.5, .5], [.85, .5], [.5, .15], [.5, .85]].some(function (f) {
          var el = document.elementFromPoint(pr.left + pr.width * f[0], pr.top + pr.height * f[1]);
          if (!el || el === document.body || el === document.documentElement || el.closest('.hp-ov,.cn-pill,.ri-pill')) return false;
          var cs = getComputedStyle(el); if (cs.position === 'fixed') return false;
          return [].some.call(el.childNodes, function (n) {
            if (n.nodeType !== 3 || !n.nodeValue.trim()) return false;
            var rg = document.createRange(); rg.selectNodeContents(n);
            return [].some.call(rg.getClientRects(), function (r) { return !(r.right <= pr.left || r.left >= pr.right || r.bottom <= pr.top || r.top >= pr.bottom); });
          }) && (cov = true);
        });
        pill.style.visibility = '';
      }
      pill.classList.toggle('hp-cover', cov);
    }
    place(); window.addEventListener('resize', place);
    var lastY = window.scrollY;
    window.addEventListener('scroll', function () {
      var y = window.scrollY, d = y - lastY, end = y < 40 || window.innerHeight + y >= document.documentElement.scrollHeight - 40;
      if (end || d < -6) pill.classList.remove('hp-tuck'); else if (d > 6) pill.classList.add('hp-tuck');
      if (Math.abs(d) > 6 || end) lastY = y;
      clearTimeout(rest); rest = setTimeout(place, 220);
    }, { passive: true });
    var rest = 0;
    setInterval(place, 800);   /* 29 Nov 2026: a results card can open without a tap (Defuse's clock); Help checks for it all the time, cheaply */
    document.addEventListener('click', function () { setTimeout(place, 350); }, true);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

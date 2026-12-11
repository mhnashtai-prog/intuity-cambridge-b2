/* the results card's reward (11 Nov 2026): loads /tools/check-reward.js */
(function(){ if(window.CheckReward) return; var s=document.createElement('script'); s.src='/tools/check-reward.js?v=2'; (document.head||document.documentElement).appendChild(s); })();
/* ═══════════════════════════════════════════════════════════════════════
   READING — THE ENGINE

   A page is a shell plus a config object, the pattern vocab.js set for the
   vocabulary trio and mc.js took up for Use of English:

     window.RD = { part:5, texts:10, path:n => '…/multiple-choice' + n + '.json' };

   PART 5 TODAY. The shape is meant to take Parts 6 and 7 as well: the
   header, the rows, the dots, the modal and the marking are the same job
   on different nouns, exactly as they were across the four Use of English
   parts. What differs is what an OPTION is, and that is one function.

   THE DATA
   Each file is { title, subtitle, cards[] } and a card is
   { text, question, choices[4], answer, highlight }. The text is a chunk
   of the passage; `highlight` is the sentence that PROVES the answer, and
   it is present on all 76 cards across the ten texts. Nothing else in this
   product carries evidence like that.

   TWO VIEWS
     Per question   one chunk, one question — the default, because on a
                    phone this is the only readable form
     Full text      the chunks joined into the passage, questions below —
                    harder, and closer to what Cambridge actually sets,
                    where finding the evidence IS the skill

   Marking reveals the highlight inside the chunk. Before marking it would
   simply be the answer.
   ═══════════════════════════════════════════════════════════════════════ */
(function () {
'use strict';

var CFG = window.RD || {};

/* ── TWO SHAPES, ONE ENGINE ──────────────────────────────────────────────
   'mc'  Part 5 — chunks, each with its own question and four choices
   'gap' Part 6 — ONE text with six gaps and SEVEN sentences

   The difference is not cosmetic. In Part 5 each question carries its own
   private options, so answering one tells you nothing about the next. In
   Part 6 the seven sentences are a CLOSED SET shared by six gaps: place
   one and it is gone, the field narrows, and elimination is a real
   strategy. That is most of what Part 6 tests, and it is why the old data
   — four private choices per gap — had to be replaced rather than styled.

   Everything above the card is identical either way: the header, the
   rows, the dots, the toggle, the bar, the overlay, the marking. Three
   functions ask which shape they are in, and nothing else does. */
var GAPPED = CFG.kind === 'gap';
var MATCH  = CFG.kind === 'match';

/* ── PART 7: WHY THIS ONE HAS NO MODAL ───────────────────────────────────
   The container follows the length of the option, and Part 7's options are
   the shortest in the product: a single letter, four to six of them.
   Measured across seven texts, the statements run to a median of 83
   characters and the sections to 366.

   So the letters go INLINE, in a row under the statement. A tooltip would
   cost a tap to open and a tap to choose where the row costs one, and a
   modal would hide the statement you are answering. Part 5 gets a modal
   because its options are whole sentences; Part 6 gets one because its
   sentences run to 133 characters. Part 7 needs neither, and giving it one
   for consistency would be consistency in the wrong place. */
var BANKS = [];   /* one per text; null where a file is missing */
var bi = 0;       /* which text */
var qi = 0;       /* which question, in the per-question view */
var answers = {}; /* question index -> option index */
/* SHOW ANSWER (12 Nov 2026, the teacher's request): a question the pupil asks to see is
   answered for them and its link to the text fills green: the evidence sentence in
   Part 5, the words that lock the sentence into the gap in Part 6 (data: clues), the
   words that match the statement in Part 7 (data: evidence). A shown question scores
   no mark, so the score stays honest. After marking, every miss shows its link too. */
var shown = {};
/* CHECK, NOT SHOW (30 Nov 2026, a class of 17: pupils tapped "Show answer" on every question to check
   their own, and a whole text came back 0 / 12, right answers included). The button is Check now:
   a right answer stays the pupil's and keeps its mark (checked[i]); a not-yet one shows the answer and
   its evidence, scores no mark, and keeps what he chose (tried[i]) for the results. */
var checked = {}, tried = {};
function isRight(i) { return answers[i] === rightFor(i) && (!shown[i] || !!checked[i]); }
/* 25 Nov 2026 (the owner): after marking, EVERY answer shows its link to the text, right ones
   too: a lucky guess and a found answer look alike until the pupil sees the evidence */
function lit(i) { return !!shown[i] || marked; }
/* wrap each phrase (raw text) in an already-escaped string, longest first, once each */
function fill(html, phrases, cls) {
  (phrases || []).slice().sort(function (a, b) { return b.length - a.length; }).forEach(function (ph) {
    var e = esc(ph); if (!e) return; var at = html.indexOf(e); if (at < 0) return;
    html = html.slice(0, at) + '<span class="' + (cls || 'rd-evi') + '">' + e + '</span>' + html.slice(at + e.length);
  });
  return html;
}
(function () {
  var st = document.createElement('style');
  st.textContent = '.rd-evi{background:rgba(95,164,43,.24)!important;box-shadow:inset 0 -2px 0 #5FA42B!important;border-radius:2px;padding:0 1px}' +
    '.rd-show{display:inline-flex;align-items:center;min-height:30px;margin:.55rem 0 0;padding:0 .9rem;border-radius:999px;border:1.5px solid #5FA42B;background:#F2F8EC;color:#3B6D1A;' +
      'font:700 .62rem/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;cursor:pointer}' +
    '.rd-show:active{transform:scale(.97)}' +
    '.rd-link{margin:.4rem 0 .2rem;padding:.5rem .7rem;border-left:3px solid #5FA42B;background:#F2F8EC;font-size:.84rem;line-height:1.45;color:#2E3B26}' +
    '.rd-link b{font:700 .6rem/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:#3B6D1A;display:block;margin-bottom:.25rem}' +
    '.rd-slot.shown,.rd-gap.shown{border-color:#5FA42B!important}html body .rd-picks .rd-pick.chosen.shown:not(.ok):not(.no){background:#5FA42B!important;color:#fff!important;border-color:#5FA42B!important}';
  (document.head || document.documentElement).appendChild(st);
  /* 25 Nov 2026: the toggle pinned above the bar; the statement in hand; criticism-free */
  var st2 = document.createElement('style');
  st2.textContent =
    '.viewrow{position:fixed!important;left:0;right:0;bottom:var(--rd-bar-h,64px);z-index:39;display:flex!important;flex-direction:column;align-items:center;gap:.45rem;margin:0!important;' +
      'padding:.5rem 12px;background:#F3F1ED;border-top:1px solid rgba(20,17,14,.1);box-shadow:0 -6px 14px -10px rgba(20,17,14,.25)}' +
    /* 26 Nov 2026 (the owner: "remove the duplicate from the footer and allow more space for
       text"): the pages are switched from the pill beside the title; the footer's toggle stays
       in the page only as the engine's record of the open page. The strip shows only when
       something is in hand, and otherwise gives its height back to the text. */
    /* (26 Nov 2026, later: "revert to the duplicate being present in the footer; merge two
       footers into one") the toggle is back at the foot, ON the Submit bar: one row */
    '#bar.rd-onebar{display:flex!important;align-items:center;justify-content:space-between;gap:.6rem;padding-left:14px!important;padding-right:14px!important}' +
    '#bar.rd-onebar{flex-wrap:nowrap!important}' +
    '#bar.rd-onebar .viewtog{margin:0!important;flex:none}' +
    '#bar.rd-onebar .viewbtn{padding:.55rem .72rem!important;font-size:.68rem!important}' +
    '#bar.rd-onebar #btnSubmit{padding-left:.9rem!important;padding-right:.9rem!important;font-size:.68rem!important;letter-spacing:.07em!important}' +
    '#bar.rd-onebar #btnSubmit{flex:1 1 auto;min-width:0;max-width:15rem;margin:0!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '.viewrow:not(:has(.rd-carry:not([hidden]))){display:none!important}' +
    'body{padding-bottom:calc(var(--rd-bar-h,64px) + var(--rd-pin-h,52px) + 18px)!important}' +
    '.rd-carry{width:100%;max-width:40rem}.rd-carry[hidden]{display:none}' +
    '.rd-carry-q{font-size:.9rem;line-height:1.35;color:#1E1A17;margin-bottom:.4rem}.rd-carry-q b{font:700 .7rem/1 "Geist Mono",ui-monospace,monospace;color:#8E6238;margin-right:.45rem}' +
    '.rd-carry-l{display:flex;gap:.45rem}.rd-carry-l .rd-pick{min-width:40px;min-height:40px}' +
    /* (26 Nov 2026, the owner: "remove the highlight from the selected statement") the statement in hand
       is remembered and pinned on the Sections page, but not marked in the list */
    '.rd-st-q{cursor:pointer}' +
    /* criticism-free (as Writing and Use of English): what the pupil chose is grey, never rust or struck */
    '.rd-slot.no,.rd-gap.no,.rd-gap.no .sen{color:#8C857B!important;text-decoration:none!important;border-color:rgba(20,17,14,.15)!important;background:rgba(20,17,14,.04)!important}' +
    'html body .rd-picks .rd-pick.no{background:#E8E3DB!important;color:#8C857B!important;border-color:#D6CFC4!important;text-decoration:none!important}' +
    '.tdot.no{background:#CFC8BD!important}.ov-bars .no,.ov-bar.no{background:#CFC8BD!important}' +
    '.ov-was{color:#8C857B}' +
    '.ri-pill{bottom:calc(var(--rd-bar-h,64px) + var(--rd-pin-h,52px) + 10px)!important}';
  (document.head || document.documentElement).appendChild(st2);
  function mountCarry() {
    var vr = document.querySelector('.viewrow'); if (!vr || $('rdCarry')) return;
    var c = document.createElement('div'); c.id = 'rdCarry'; c.className = 'rd-carry'; c.hidden = true;
    vr.insertBefore(c, vr.firstChild);
    /* one footer: the Text | Questions toggle joins the Submit bar */
    var tg = vr.querySelector('.viewtog'), bar = $('bar');
    if (tg && bar) { bar.insertBefore(tg, $('btnSubmit')); bar.classList.add('rd-onebar'); }
    if (window.ResizeObserver) { new ResizeObserver(fitPins).observe(vr); var b = $('bar'); if (b) new ResizeObserver(fitPins).observe(b); }
    fitPins();
  }
  if (document.readyState !== 'loading') mountCarry(); else document.addEventListener('DOMContentLoaded', mountCarry);
})();
function showAnswer(i) {
  if (marked || shown[i]) return;
  var k = rightFor(i);
  if (answers[i] === k) { checked[i] = true; shown[i] = true; sfx('tick'); closeSheet(); render(); return; }
  if (answers[i] !== undefined) tried[i] = answers[i];
  if (GAPPED) for (var g in answers) if (answers[g] === k) delete answers[g];
  answers[i] = k; shown[i] = true; closeSheet(); render();
  setTimeout(function () { var e = document.querySelector('[data-lit="' + i + '"] .rd-evi, [data-lit="' + i + '"].rd-evi, .rd-evi[data-for="' + i + '"]') || document.querySelector('[data-lit="' + i + '"]');
    if (e) try { e.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (x) {} }, 60);
}
var marked = false;
var retrying = false, firstTry = '';   /* 28 Nov 2026: a second try is of the Not yet ones only; the first try stays the score */
/* TWO PAGES, AS THE PAPER (26 Nov 2026, the owner: "a toggle that gives them two screens:
   one for text and one for questions"). 'full' is the TEXT page in every Part; 'one' is the
   other page: Part 5 Questions, Part 6 Sentences, Part 7 Statements. Parts 5 and 6 open on
   their text, as the owner asked (26 Nov 2026); Part 7 on its statements. */
var view = MATCH ? 'one' : 'full';
var QMODE = (function () { try { return localStorage.getItem('be2.read5.qmode') || 'one'; } catch (e) { return 'one'; } })();   /* Part 5's Questions page: 'one' at a time (the default) or 'all' */
var sawQs = false;   /* Part 5: the question in hand is pinned on the Text page only once the pupil has been to the Questions */
var PLACE = {};   /* scroll position per view and text */
var cur7 = 0;     /* the question, gap or statement in hand, carried onto the other page */

function $(id) { return document.getElementById(id); }
function esc(s) {
  return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
    return { '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;' }[c];
  });
}
function sfx(n) { try { if (window.SFX && SFX[n]) SFX[n](); } catch (e) {} }
var LETTER = ['A','B','C','D','E','F','G','H'];
/* Part 6's letters (26 Nov 2026): the sentences a pupil can use are lettered A, B, C… in order,
   the worked example's sentence skipped. LETTER[k] stopped at F, so every text's seventh
   sentence read 'undefined', and where the example sat mid-list a letter was missing. */
function L6(k) {
  var t = T(), n = 0;
  for (var j = 0; j < k; j++) if (!(t.example && t.example.sentence === j)) n++;
  return LETTER[n] || '';
}

/* ── LOADING ────────────────────────────────────────────────────────────
   Every text is asked for at once. A miss is not an error — it is a text
   that has not been written — so its tab arrives disabled rather than
   absent, and the row still says how long the ladder is. */
var wanted = [];
for (var n = 1; n <= (CFG.texts || 10); n++) wanted.push(n);

Promise.all(wanted.map(function (n) {
  return fetch(CFG.path(n), { cache:'no-store' })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (j) {
      if (!j) return null;
      if (GAPPED) return (j.text && j.sentences && j.answers) ? j : null;
      if (MATCH)  return (j.sections && j.questions && j.questions.length) ? j : null;
      return (j.cards && j.cards.length) ? j : null;
    })
    .catch(function () { return null; });
})).then(function (list) {
  if (DRILL) { BANKS = [drillBank(list)]; paintTexts(); openText(0); return; }
  BANKS = list;
  var first = BANKS.findIndex(function (b) { return b; });
  if (first < 0) throw new Error('no texts available');
  /* a text that is due comes first */
  var due = BANKS.findIndex(function (b, i) { return b && isDue(i); });
  if (due > -1) first = due;
  /* a text left half-done comes back first */
  try { var last = +localStorage.getItem(DRAFTPRE + 'last'); if (localStorage.getItem(DRAFTPRE + 'last') != null && BANKS[last] && draftLoad(last)) first = last; } catch (e) {}
  paintTexts();
  openText(first);
}).catch(function (err) {
  $('board').innerHTML = '<div class="loading">Couldn\u2019t load ('
    + esc(err.message) + ').</div>';
});

var T = function () { return BANKS[bi]; };

/* ── THE SKILL PROFILE (12 Nov 2026) ─────────────────────────────────────
   Every Part 5 question and every Part 6 gap carries the skill it tests
   (data: card.skill, clue.skill). Each checked answer is kept per skill on
   the phone, the last 20 of each; the results card shows the bars and names
   the weakest as the next target. In Part 5 the target opens a drill: five
   questions of that skill from different texts (?skill=…). */
var SKILLS = GAPPED ? {
    reference: ['Pronoun links', 'this, they, such, another'],
    linker: ['Linking words', 'however, also, by contrast'],
    sequence: ['Time and order', 'first, then, by the end'],
    topic: ['Topic links', 'the same idea in other words'] }
  : MATCH ? null : {
    detail: ['Detail', 'a fact the text states'],
    attitude: ['Attitude', 'how someone feels or thinks'],
    inference: ['Inference', 'what the text suggests'],
    reference: ['Reference', "what 'it' or 'this' points to"],
    meaning: ['Meaning in context', 'what a phrase means here'],
    purpose: ['Purpose', 'why the writer includes something'],
    gist: ['Main idea', 'the point of a paragraph or the ending'] };
var SKKEY = 'intuity.reading.skills.v1', SKPRE = 'p' + (CFG.part || 0) + '.';
var DRILL = !GAPPED && !MATCH ? new URLSearchParams(location.search).get('skill') : null;
if (DRILL && !(SKILLS && SKILLS[DRILL])) DRILL = null;
function skillOfQ(i) { return GAPPED ? ((T().clues || [])[i] || {}).skill : MATCH ? null : (cards()[i] || {}).skill; }
function skRead() { try { return JSON.parse(localStorage.getItem(SKKEY) || '{}') || {}; } catch (e) { return {}; } }
function skRecord(idx) {
  if (!SKILLS) return; var s = skRead();
  idx.forEach(function (i) { var k = skillOfQ(i); if (!k) return; var a = s[SKPRE + k] || []; a.push(isRight(i) ? 1 : 0); s[SKPRE + k] = a.slice(-20); });
  try { localStorage.setItem(SKKEY, JSON.stringify(s)); } catch (e) {}
}
function skPanel() {
  if (!SKILLS) return '';
  var s = skRead(), rows = [], target = null;
  Object.keys(SKILLS).forEach(function (k) {
    var a = s[SKPRE + k] || []; if (!a.length) return;
    var pct = Math.round(100 * a.reduce(function (x, y) { return x + y; }, 0) / a.length);
    rows.push({ k: k, n: a.length, pct: pct });
    if (a.length >= 3 && pct < 100 && (!target || pct < target.pct)) target = { k: k, pct: pct };
  });
  if (!rows.length) return '';
  /* 30 Nov 2026 (the class's first texts): with no skill at three questions yet, six empty bars reading
     "1 of 3" were all a pupil saw; one quiet line says when the profile comes instead */
  if (!rows.some(function (r) { return r.n >= 3; }))
    return '<div class="sk"><div class="sk-h">Your reading skills</div><div class="sk-go">Your skill profile appears after a couple more texts: each skill needs three questions of its kind.</div></div>';
  /* and it says the bars are every text so far, not this one (a 12 / 12 above bars at 75% puzzled a pupil) */
  return '<div class="sk"><div class="sk-h">Your reading skills \u00b7 all your texts so far</div>' + rows.map(function (r) {
      return '<div class="sk-r' + (target && target.k === r.k ? ' t' : '') + '"><span class="sk-n">' + esc(SKILLS[r.k][0]) + '<small>' + esc(SKILLS[r.k][1]) + '</small></span>' +
        /* 28 Nov 2026 (a pupil's-eye audit: "I'm 0% at detail? It was one question"): a skill
           shows a score only after three questions of its kind; before that, how far it has got */
        (r.n < 3 ? '<span class="sk-b"></span><span class="sk-p sk-wait">' + r.n + ' of 3</span></div>'
                 : '<span class="sk-b"><i style="width:' + r.pct + '%"></i></span><span class="sk-p">' + r.pct + '%</span></div>');
    }).join('') +
    (target ? '<div class="sk-go">Next target: <b>' + esc(SKILLS[target.k][0]) + '</b>' +
      /* 28 Nov 2026: the target opens the Drill on that skill, one chunk at a time (reading-lab) */
      ' <a class="rd-show" href="/skills/reading/reading-lab.html?part=' + (CFG.part || 5) + '&mode=drill&skill=' + target.k + '">Drill 5 \u2192</a>' + '</div>' :
      '<div class="sk-go">' + (rows.some(function (r) { return r.n < 3; }) ? 'Each skill shows a score after three questions of its kind.' : 'No weak spot yet. Keep going.') + '</div>') + '</div>';
}
(function () {
  var st = document.createElement('style');
  st.textContent = '.sk{margin:.9rem 0 .2rem;text-align:left;border-top:1px solid rgba(20,17,14,.1);padding-top:.7rem}' +
    '.sk-h{font:700 .6rem/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.16em;text-transform:uppercase;color:#6B655C;margin:0 0 .5rem}' +
    '.sk-r{display:grid;grid-template-columns:minmax(0,1fr) 34% 2.6rem;align-items:center;gap:.5rem;margin:.32rem 0}' +
    '.sk-n{font-size:.8rem;font-weight:600;line-height:1.15}.sk-n small{display:block;font-weight:400;font-size:.68rem;color:#8A847C}' +
    '.sk-b{height:8px;border-radius:4px;background:rgba(20,17,14,.08);overflow:hidden}.sk-b i{display:block;height:100%;background:#5FA42B;border-radius:4px}' +
    '.sk-r.t .sk-b i{background:#C2956E}.sk-r.t .sk-n{color:#9A5A2C}' +
    '.sk-p{font:600 .72rem/1 "Geist Mono",ui-monospace,monospace;text-align:right}.sk-p.sk-wait{font-weight:400;color:#8A847C;white-space:nowrap}' +
    '.sk-go{font-size:.8rem;margin:.5rem 0 0;color:#4A443D}.sk-go .rd-show{margin:0 0 0 .3rem;text-decoration:none;vertical-align:middle}';
  (document.head || document.documentElement).appendChild(st);
})();
/* five questions of one skill, from different texts; each keeps its own chunk */
function drillBank(list) {
  var pool = [];
  list.forEach(function (b, n) { if (b && b.cards) b.cards.forEach(function (c, k) { if (c.skill === DRILL) pool.push({ c: c, n: n, k: k }); }); });
  for (var z = pool.length - 1; z > 0; z--) { var j = Math.floor(Math.random() * (z + 1)), x = pool[z]; pool[z] = pool[j]; pool[j] = x; }
  var seen = {}, pick = [];
  pool.forEach(function (p) { if (pick.length < 5 && !seen[p.n]) { seen[p.n] = 1; pick.push(p); } });
  pool.forEach(function (p) { if (pick.length < 5 && pick.indexOf(p) < 0) pick.push(p); });
  return { title: SKILLS[DRILL][0] + ' questions', subtitle: 'Five ' + SKILLS[DRILL][1].replace(/^a |^the /, '') + ' questions from different texts',
    cards: pick.map(function (p) { var c = JSON.parse(JSON.stringify(p.c)); c._rid = 'p5-' + p.n + '-' + p.k; return c; }) };
}

/* ONE OF THE THREE. A unit is what the dots count and what the paged view
   shows one of: a question card in Part 5, a gap in Part 6. */
function count() {
  if (GAPPED) return T().answers.length;
  if (MATCH)  return T().questions.length;
  return T().cards.length;
}
/* The section letters, in the order the paper prints them. */
function letters() { return Object.keys(T().sections || {}); }
function cards() { return T().cards || []; }

/* Which paragraph holds gap n. Read from the text rather than assumed, so
   a paragraph may hold any gaps in any arrangement. */
function paraOf(n) {
  var t = T().text || [];
  for (var i = 0; i < t.length; i++) {
    if (String(t[i]).indexOf('{' + n + '}') > -1) return i;
  }
  return 0;
}
/* Which sentences are already spent. A sentence placed at gap 3 is gone
   for gaps 4-6 — that is the whole exercise, so the bank has to say so. */
function usedBy(gap) {
  var out = {};
  for (var k in answers) if (+k !== gap) out[answers[k]] = true;
  return out;
}

/* ── THE ROWS ───────────────────────────────────────────────────────────
   Three levels of choice, three controls, one home each: which part
   (header links, in the page), which text (set-tabs), which question (the
   dots between the arrows). The view toggle is the fourth, and it asks a
   different question — how much of one text is on screen. */
/* 29 Nov 2026 (two experts' walk-through: "nothing says which to do next"): a text handed in shows
   its score on its tab, as Use of English's sets do (a perfect one, a star), so the next one stands out */
function scoreBadge(i) {
  if (!CFG.scoreKey) return '';
  try { var p = (JSON.parse(localStorage.getItem(CFG.scoreKey) || '{}') || {})[i]; }
  catch (e) { return ''; }
  return p == null ? '' : '<span class="pct">' + (p === 100 ? '\u2605' : p + '%') + '</span>';
}
function paintTexts() {
  $('setTabs').innerHTML = BANKS.map(function (b, i) {
    return '<button class="vtab' + (i === bi ? ' active' : '') + (b && isDue(i) ? ' due' : '') + '" type="button" data-i="' + i + '"'
      + (b ? (isDue(i) ? ' title="Missed last time: read it again"' : '') : ' disabled aria-disabled="true" title="Not written yet"') + '>'
      + (DRILL ? esc(SKILLS[DRILL][0]) : 'Text ' + (i + 1)) + (b && isDue(i) ? '<i class="due-dot" aria-hidden="true"></i>' : '')
      + (b && !DRILL ? scoreBadge(i) : '') + '</button>';
  }).join('');
  $('setTabs').querySelectorAll('.vtab').forEach(function (b) {
    b.onclick = function () { if (!b.disabled && +b.dataset.i !== bi) openText(+b.dataset.i); };
  });
  syncHeader();
}

/* A TEXT IN PROGRESS IS KEPT (30 Nov 2026, the owner, after pupils lost work by leaving a page: "the data
   has to be kept at least till it is submitted"). Answers not yet handed in are saved on the phone, per
   text; opening the Part again goes back to that text with them in place. Submit clears the draft. */
var DRAFTPRE = 'intuity.reading.draft.p' + (CFG.part || 0) + '.';
function draftSave() {
  if (DRILL || marked || retrying || !Object.keys(answers).length) return;
  try { localStorage.setItem(DRAFTPRE + bi, JSON.stringify({ a: answers, s: shown, c: checked, t: tried, at: Date.now() })); localStorage.setItem(DRAFTPRE + 'last', String(bi)); } catch (e) {}
}
function draftLoad(i) {
  try { var d = JSON.parse(localStorage.getItem(DRAFTPRE + i) || 'null');
    if (d && d.a) return d; } catch (e) {}   /* no expiry (11 Dec 2026): a draft stays until he submits or deletes it */
  return null;
}
function draftDrop(i) { try { localStorage.removeItem(DRAFTPRE + i); if (localStorage.getItem(DRAFTPRE + 'last') === String(i)) localStorage.removeItem(DRAFTPRE + 'last'); } catch (e) {} }
function openText(i) {
  if (!BANKS[i]) return;
  bi = i; qi = 0; answers = {}; shown = {}; checked = {}; tried = {}; marked = false; retrying = false;
  if (!DRILL) { var dr = draftLoad(i); if (dr) { answers = dr.a || {}; shown = dr.s || {}; checked = dr.c || {}; tried = dr.t || {}; } }
  paintTexts(); render();
}

function rightFor(i) {
  if (GAPPED) return T().answers[i];
  /* Part 7 stores the answer as a LETTER, not an index — the sections are
     keyed by letter and so is the key. Compared as given, rather than
     converted, so nothing depends on the order of Object.keys. */
  if (MATCH)  return T().questions[i].answer;
  return cards()[i].answer;
}

function paintDots() {
  var n = count();
  var list = [];
  for (var k = 0; k < n; k++) list.push(k);
  $('tdots').innerHTML = list.map(function (i) {
    var a = answers[i], cls = 'tdot';
    if (marked && a !== undefined) cls += (a === rightFor(i) ? ' ok' : ' no');
    else if (a !== undefined) cls += ' filled';
    if (view === 'one' && i === qi) cls += ' cur';
    return '<button class="' + cls + '" type="button" data-i="' + i +
           '" aria-label="' + (GAPPED ? 'Gap ' : 'Question ') + (i + 1) + '"></button>';
  }).join('');
  $('tdots').querySelectorAll('.tdot').forEach(function (b) {
    b.onclick = function () {
      var i = +b.dataset.i;
      if (MATCH) {
        var st = $('board').querySelector('.rd-st[data-i="' + i + '"]');
        if (st) st.scrollIntoView({ behavior:'smooth', block:'center' });
        return;
      }
      if (view === 'one') { qi = i; render(); return; }
      var sel = GAPPED ? '.rd-gap[data-i="' + i + '"]' : '.rd-q[data-i="' + i + '"]';
      var el = $('board').querySelector(sel);
      if (el) el.scrollIntoView({ behavior:'smooth', block:'center' });
    };
  });
  $('prevSet').disabled = view !== 'one' || qi === 0;
  $('nextSet').disabled = view !== 'one' || qi === n - 1;
  /* 25 Nov 2026: no row of empty dots before the pupil has answered something */
  var sr = document.querySelector('.setrow'); if (sr) sr.style.display = 'none';   /* each page shows every question: the dots were a second map of it */
}

/* ── THE CARD ───────────────────────────────────────────────────────────*/
function passageHTML(card, i) {
  var t = esc(card.text);
  /* THE EVIDENCE, AND WHAT IT ACTUALLY IS.
     `highlight` is present on all 75 cards, but it is not one thing:
     measured across the ten texts, 39 are a literal quote from the chunk
     and 36 are a GLOSS — "admits he might have regrets in the future",
     "It didn't suit his personality". Roughly half and half.

     So the mark in the passage is attempted and not assumed. Where the
     string is found it is highlighted; where it is a gloss nothing is
     drawn, and the line survives to the review card instead, which reads
     it as a reason rather than a quotation. Better a missing mark than a
     mangled passage — and better than pretending a paraphrase is a
     sentence in the text. */
  if ((marked || shown[i]) && card.highlight) {
    var h = esc(card.highlight);
    if (t.indexOf(h) > -1) t = t.split(h).join('<span class="rd-evi" data-for="' + i + '">' + h + '</span>');
  }
  return '<div class="rd-passage"' + (shown[i] ? ' data-lit="' + i + '"' : '') + '><p>' + t + '</p></div>';
}

function slotHTML(card, i) {
  var a = answers[i], has = a !== undefined;
  var ok = marked && has && a === card.answer;
  var bad = marked && has && !ok;
  var body = has
    ? '<span class="let">' + LETTER[a] + '</span><span>' + esc(card.choices[a]) + '</span>'
    : '<span class="let">?</span><span>Choose an answer</span>';
  return '<button class="rd-slot' + (has ? ' filled' : '') + (ok && !shown[i] ? ' ok' : '') + (shown[i] ? ' shown' : '') +
         (bad ? ' no' : '') + '" type="button" data-i="' + i + '"' +
         (marked || shown[i] ? ' disabled' : '') + '>' + body + '</button>' +
         (!marked && !shown[i] && answers[i] !== undefined ? '<button class="rd-show" type="button" data-s="' + i + '">Check</button>' : '') +
         (bad ? '<div class="rd-fix"><span class="let">' + LETTER[card.answer] +
                '</span><span>' + esc(card.choices[card.answer]) + '</span></div>' : '');
}

function questionHTML(card, i) {
  return '<div class="rd-q" data-i="' + i + '">' +
    '<div class="rd-qn">Question ' + (i + 1) + ' of ' + cards().length + '</div>' +
    '<div class="rd-qt">' + esc(card.question) + '</div>' +
    slotHTML(card, i) + '</div>';
}

/* ── THE GAP ───────────────────────────────────────────────────────────
   The same pill every gap in this product wears, with the number inside
   it — but wide, because what lands in it is a whole sentence rather than
   a word. Empty it shows its number and invites; filled it shows the
   sentence you placed. */
/* ── THE GAP, AS THE PAPER PRINTS IT ─────────────────────────────────────
   Cambridge sets a Part 6 gap as a SHORT numbered box on its own line:
   a rule running across the column with the question number in a small
   shaded square at the left. It is deliberately not the width of a
   sentence — the box marks the JOIN between two paragraphs, and a wide
   bar saying "Choose a sentence" made it look like a field to fill in
   rather than a seam to close.

   So empty, the gap is that box: number, short rule, nothing else.
   Filled, it opens out to show the sentence you placed, because at that
   point you need to read the paragraph back and hear whether it works —
   which is the only way to check a Part 6 answer. Two states, two
   shapes, and the empty one matches the printed paper. */
function gapHTML(i) {
  var a = answers[i], has = a !== undefined;
  var ok = marked && has && a === T().answers[i];
  var bad = marked && has && !ok;
  var cls = 'rd-gap' + (has ? ' filled' : ' empty') + (ok && !shown[i] ? ' ok' : '') + (shown[i] ? ' shown' : '') + (bad ? ' no' : '');
  var cl = (T().clues || [])[i], on = lit(i) && cl;
  var sen = has ? esc(T().sentences[a]) : '';
  if (on && has && a === T().answers[i]) sen = fill(sen, cl.sentence);
  var inner = '<span class="let">' + (i + 1) + '</span>' +
              (has ? '<span class="sen">' + sen + '</span>'
                   : '<span class="rule"></span>');
  return '<button class="' + cls + '" type="button" data-i="' + i + '"' + (shown[i] ? ' data-lit="' + i + '"' : '') +
    (marked || shown[i] ? ' disabled' : '') + '>' + inner + '</button>' +
    (on ? '<span class="rd-link" style="display:block"><b>The link</b>' + esc(cl.why) + '</span>' : '') +
    (bad ? '<div class="rd-fix"><span class="let">' + (i + 1) + '</span><span>' +
           esc(T().sentences[T().answers[i]]) + '</span></div>' : '');
}

/* Part 6, the Sentences page: the seven sentences, A to G. One placed elsewhere says where,
   and stays where it is in the list, so the field visibly narrows; tapping it moves it. */
function sentencesHTML() {
  var t = T(), at = {};
  for (var g in answers) at[answers[g]] = +g;
  return '<div class="rd-o6s">' + t.sentences.map(function (sen, k) {
    if (t.example && t.example.sentence === k) return '';
    var placed = at[k] !== undefined, cls = 'rd-o6' + (placed ? ' placed' : '') + (placed && at[k] === cur7 ? ' chosen' : '');
    if (marked) { var right = t.answers.indexOf(k); cls += right > -1 && answers[right] === k ? ' ok' : (placed ? ' no' : ''); }
    return '<button class="' + cls + '" type="button" data-k="' + k + '"' + (marked ? ' disabled' : '') + '>' +
      '<span class="let">' + L6(k) + '</span><span>' + esc(sen) +
      (placed ? '<small class="rd-in">in gap ' + (at[k] + 1) + '</small>' : '') + '</span></button>';
  }).join('') + '</div>';
}

function gappedHTML() {
  var t = T();
  var paras = t.text;
  return paras.map(function (p) {
    /* the green link: phrases of each lit gap in its own paragraph and the next */
    var pi = t.text.indexOf(p), ph = [];
    (t.clues || []).forEach(function (c, g) {
      if (!c || !lit(g)) return;
      var gp = -1; t.text.forEach(function (x, k) { if (x.indexOf('{' + (g + 1) + '}') > -1) gp = k; });
      if (pi === gp || pi === gp + 1) ph = ph.concat(c.text || []);
    });
    return '<p>' + fill(esc(p), ph).replace(/\{(\d+)\}/g, function (_, n) {
      n = +n;
      /* {0} IS THE WORKED EXAMPLE, not a gap.
         The schema numbers the example 0 and the gaps 1-6, exactly as the
         paper prints them — so the placeholders run 0…6 while `answers`
         has six entries. Without this branch {0} resolved to gapHTML(-1),
         which is answers[-1]: no gap, no letter, and a broken card on the
         opening paragraph of every text.

         Rendered filled and inert, like the example in Part 1: it is the
         paper's answer, not a slot you could have filled. */
      if (n === 0) {
        var ex = t.example;
        if (!ex) return '';
        return '<span class="rd-eg">' + esc(t.sentences[ex.sentence]) + '</span>';
      }
      return gapHTML(n - 1);
    }) + '</p>';
  }).join('');
}

/* ── PART 7 ──────────────────────────────────────────────────────────── */
function statementHTML(q, i) {
  var a = answers[i], has = a !== undefined;
  var ok = marked && has && a === rightFor(i);
  var bad = marked && has && !ok;
  return '<div class="rd-st" data-i="' + i + '">' +
    '<div class="rd-st-n">' + (q.number != null ? q.number : (i + 1)) + '</div>' +
    '<div class="rd-st-q">' + esc(q.question) + '</div>' +
    '<div class="rd-picks">' + letters().map(function (L) {
      var cls = 'rd-pick' + (a === L ? ' chosen' : '');
      if (shown[i] && a === L) cls += ' shown';
      else if (shown[i] && tried[i] === L) cls += ' no';   /* his choice before Check: a not yet */
      else if (marked && a === L) cls += ok ? ' ok' : ' no';
      if (marked && !ok && L === rightFor(i)) cls += ' key';
      return '<button class="' + cls + '" type="button" data-i="' + i +
             '" data-l="' + L + '"' + (marked || shown[i] ? ' disabled' : '') + '>' + L + '</button>';
    }).join('') + '</div>' +
    (!marked && !shown[i] && answers[i] !== undefined ? '<button class="rd-show" type="button" data-s="' + i + '">Check</button>' : '') +
    (bad ? '<div class="rd-st-fix">The answer is ' + esc(rightFor(i)) + '</div>' : '') +
    (lit(i) ? excerpt(q, i) : '') +
  '</div>';
}

/* the sentences of the right section that hold the evidence, the evidence filled green */
function excerpt(q, i) {
  var sec = T().sections[q.answer] || '', ev = q.evidence || [];
  var ss = sec.match(/[^.!?]+[.!?]+['’”]?(\s|$)/g) || [sec];
  var keep = ss.filter(function (s) { return ev.some(function (e) { return s.indexOf(e) > -1; }); });
  if (!keep.length) return q.why ? '<div class="rd-link" data-lit="' + i + '"><b>' + esc(q.answer) + '</b>' + esc(q.why) + '</div>' : '';
  return '<div class="rd-link" data-lit="' + i + '"><b>In ' + esc(q.answer) + '</b>' + keep.map(function (s) { return fill(esc(s.trim()), ev); }).join(' \u2026 ') + '</div>';
}

function sectionsHTML() {
  var t = T();
  return letters().map(function (L) {
    var ev = []; t.questions.forEach(function (q, k) { if (lit(k) && q.answer === L) ev = ev.concat(q.evidence || []); });
    return '<div class="rd-sec">' +
      '<div class="rd-sec-l">' + L + '</div>' +
      '<div class="rd-sec-t">' + fill(esc(t.sections[L]), ev) + '</div>' +
    '</div>';
  }).join('');
}

/* THE RUBRIC (26 Nov 2026, the owner). Above the text, the paper's own instructions, in
   the words pupils will read on the day, in place of a label that repeated the header and
   the title. Beside it, a ring to the other page: from the text to the questions, and back. */
var NUMW = ['','one','two','three','four','five','six','seven','eight','nine','ten'];
function rubricHTML() {
  var t = T(), r;
  if (MATCH) {
    var qs = t.questions || [], a = qs[0] && qs[0].number != null ? qs[0].number : 1, z = qs.length ? (qs[qs.length - 1].number != null ? qs[qs.length - 1].number : qs.length) : 10;
    var who = String(t.subtitle || 'Four people talk about their experiences.').replace(/\.\s*$/, '');
    who = who.charAt(0).toLowerCase() + who.slice(1);
    var L = letters();
    r = 'You are going to read an article in which <b>' + esc(who) + '</b>. For questions ' + a + '–' + z +
        ', choose from the people (' + L[0] + '–' + L[L.length - 1] + '). The people may be chosen more than once.';
  } else if (GAPPED) {
    var n = count(), ks = [];
    t.sentences.forEach(function (_, k) { if (!(t.example && t.example.sentence === k)) ks.push(k); });
    var extra = ks.length - n, N = NUMW[n] || String(n);
    r = 'You are going to read <b>' + esc(t.rubric || 'an article') + '</b>. ' + N.charAt(0).toUpperCase() + N.slice(1) +
        ' sentences have been removed from the article. Choose from the sentences ' + L6(ks[0]) + '–' + L6(ks[ks.length - 1]) +
        ' the one which fits each gap (1–' + n + '). There ' + (extra === 1 ? 'is one extra sentence' : 'are ' + (NUMW[extra] || extra) + ' extra sentences') +
        ' which you do not need to use.';
  } else {
    r = 'You are going to read <b>' + esc(t.rubric || 'an article') + '</b>. For questions 1–' + count() +
        ', choose the answer (A, B, C or D) which you think fits best according to the text.';
  }
  return '<div class="rd-rubric"><p>' + r + '</p></div>';
}
/* THE TITLE ROW (26 Nov 2026, the owner: "next to the title of the text, more like PLAY &
   LIST"): the text's title with the two pages beside it, the Phrase Bank's Play | List pill,
   on both pages, so the pupil always sees which page is open and the other is one tap away. */
function titleRow() {
  var t = T(), v = document.querySelectorAll('.viewbtn');
  var pages = [].map.call(v, function (b) { return [b.dataset.view, b.textContent.trim()]; });
  if (!pages.length) pages = [['full', 'Text'], ['one', 'Questions']];
  return '<div class="rd-titlerow"><div class="rd-title">' + esc(t.title || '') + '</div>' +
    '<div class="rd-pages" role="radiogroup" aria-label="Text or questions"><span>' + pages.map(function (pg) {
      return '<button type="button" role="radio" data-page="' + pg[0] + '" aria-checked="' + (view === pg[0]) + '">' + esc(pg[1]) + '</button>';
    }).join('') + '</span></div></div>';
}
document.addEventListener('click', function (e) {
  var g = e.target.closest && e.target.closest('[data-page]'); if (!g || g.dataset.page === view) return;
  sfx('tick'); setView(g.dataset.page);
});

function render() {
  var t = T(), done = Object.keys(answers).length;
  draftSave();

  if (MATCH) {
    var head = rubricHTML();
    /* SECTIONS FIRST BY DEFAULT is wrong for this part. In Part 7 the
       sections are reference — you skim them, then work the statements and
       go back. So the statements are the default view and the sections are
       one tap away, rather than 1,500 characters you must scroll past
       before reaching anything to do. */
    $('board').innerHTML = view === 'full'
      ? '<div class="mc-card">' + head + titleRow() +
        (t.subtitle ? '<div class="rd-sub">' + esc(t.subtitle) + '</div>' : '') +
        sectionsHTML() + '</div>'
      : '<div class="mc-card">' + head + titleRow() +
        t.questions.map(statementHTML).join('') + '</div>';

    $('board').querySelectorAll('.rd-pick:not([disabled])').forEach(function (b) {
      b.addEventListener('click', function () { choose(+b.dataset.i, b.dataset.l); });
    });
    $('board').querySelectorAll('.rd-st-q').forEach(function (q) {
      q.addEventListener('click', function () { cur7 = +q.closest('.rd-st').dataset.i; sfx('tick'); render(); });
    });
    paintCarry(); paintDots(); paintBar();
    return;
  }

  if (GAPPED) {
    var head = rubricHTML();
    $('board').innerHTML = '<div class="mc-card">' + head + titleRow() +
      (view === 'full'
        ? '' +
          (t.subtitle ? '<div class="rd-sub">' + esc(t.subtitle) + '</div>' : '') +
          '<div class="rd-passage">' + gappedHTML() + '</div>'
        : sentencesHTML()) + '</div>';
    /* tap a gap: it is in hand, and the Sentences page opens with it pinned */
    $('board').querySelectorAll('.rd-gap:not([disabled])').forEach(function (b) {
      b.addEventListener('click', function () { cur7 = +b.dataset.i; setView('one'); });
    });
    /* tap a sentence: it goes into the gap in hand, and the text opens at that gap, so the
       pupil reads the sentence before, the one placed, and the one after */
    $('board').querySelectorAll('.rd-o6:not([disabled])').forEach(function (b) {
      b.addEventListener('click', function () {
        var g = cur7; choose(g, +b.dataset.k); setView('full', g);
      });
    });
    paintCarry(); paintDots(); paintBar();
    return;
  }
  var head = rubricHTML();

  if (view === 'one') {
    /* QUESTIONS: every question with its four options on the page; the text is one tap away */
    sawQs = true;
    /* 4 Dec 2026 (the owner, after pupils complained of scrolling through six questions: "a toggle
       switch for per full 6 question and per card"): All 6 | One at a time. One at a time shows the
       question in hand and its options on one screen, the card arrows under it; the choice is kept. */
    var one5 = QMODE === 'one', n5 = cards().length;
    if (cur7 >= n5) cur7 = 0;
    var AR = function (d) { return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'; };
    /* 4 Dec 2026, second pass (the owner, from his phone: "a little confusing"; the order he gave):
       the header, a smaller title with one ‹ Text pill to go back, the instructions, a hairline, then
       the flat iOS switch All questions | Per question */
    $('board').innerHTML = '<div class="mc-card' + (one5 ? ' rd-one5' : '') + '">' +
      '<div class="rd-qhead"><div class="rd-qtitle">' + esc(t.title || '') + '</div>' +
        '<button type="button" class="rd-back" data-page="full" aria-label="Back to the text">\u2039 Text</button></div>' +
      head.replace('class="rd-rubric"', 'class="rd-rubric rd-rubric5"') +
      '<div class="rd-qmode"><div class="rd-seg" role="radiogroup" aria-label="How many questions">' +
        '<button type="button" role="radio" data-qmode="all" aria-checked="' + !one5 + '">All questions</button>' +
        '<button type="button" role="radio" data-qmode="one" aria-checked="' + one5 + '">Per question</button></div></div>' +
      (one5 ? q5HTML(cards()[cur7], cur7) +
        '<nav class="inav" aria-label="Questions"><button type="button" class="inav-arw" data-qstep="-1" aria-label="Previous question"' + (cur7 ? '' : ' disabled') + '>' + AR('M15 5l-7 7 7 7') + '</button>' +
        '<span class="inav-mid" aria-live="polite">' + (cur7 + 1) + ' / ' + n5 + '</span>' +
        '<button type="button" class="inav-arw" data-qstep="1" aria-label="Next question"' + (cur7 < n5 - 1 ? '' : ' disabled') + '>' + AR('M9 5l7 7-7 7') + '</button></nav>'
      : cards().map(q5HTML).join('')) + '</div>';
    $('board').querySelectorAll('[data-qmode]').forEach(function (b) {
      b.onclick = function () { if (b.dataset.qmode === QMODE) return; QMODE = b.dataset.qmode; try { localStorage.setItem('be2.read5.qmode', QMODE); } catch (e) {} sfx('tick'); render(); window.scrollTo(0, 0); };
    });
    $('board').querySelectorAll('[data-qstep]').forEach(function (b) {
      b.onclick = function () { cur7 = Math.max(0, Math.min(n5 - 1, cur7 + +b.dataset.qstep)); sfx('tick'); render(); };
    });
  } else {
    /* TEXT: the passage alone, as the paper's left-hand page; the question in hand is pinned */
    $('board').innerHTML = '<div class="mc-card">' + head + titleRow() +
      (t.subtitle ? '<div class="rd-sub">' + esc(t.subtitle) + '</div>' : '') +
      '<div class="rd-passage">' +
        cards().map(function (c, i) {
          var p = passageHTML(c, i);
          return p.replace(/^<div class="rd-passage"[^>]*>/, '').replace(/<\/div>$/, '');
        }).join('') +
      '</div></div>';
  }
  $('board').querySelectorAll('.rd-o5:not([disabled])').forEach(function (b) {
    b.addEventListener('click', function () { choose(+b.dataset.i, +b.dataset.k); });
  });
  $('board').querySelectorAll('.rd-q .rd-qt').forEach(function (q) {
    q.addEventListener('click', function () { cur7 = +q.closest('.rd-q').dataset.i; render(); });
  });
  paintCarry(); paintDots(); paintBar();
}

/* Part 5, the Questions page: the question, then its options as the paper prints them.
   After marking, the sentence in the text that settles it is quoted under it. */
function q5HTML(c, i) {
  var a = answers[i], has = a !== undefined;
  return '<div class="rd-q' + (i === cur7 && !marked ? ' inhand' : '') + '" data-i="' + i + '">' +
    '<div class="rd-qn">Question ' + (i + 1) + '</div>' +
    '<div class="rd-qt">' + esc(c.question) + '</div>' +
    '<div class="rd-o5s">' + c.choices.map(function (o, k) {
      var cls = 'rd-o5' + (a === k ? ' chosen' : '');
      if (marked || shown[i]) { if (k === c.answer) cls += ' ok'; else if (a === k || tried[i] === k) cls += ' no'; }
      return '<button class="' + cls + '" type="button" data-i="' + i + '" data-k="' + k + '"' + (marked || shown[i] ? ' disabled' : '') + '>' +
        '<span class="let">' + LETTER[k] + '</span><span>' + esc(o) + '</span></button>';
    }).join('') + '</div>' +
    (!marked && !shown[i] && has ? '<button class="rd-show" type="button" data-s="' + i + '">Check</button>' : '') +
    (lit(i) && c.highlight ? '<div class="rd-link"><b>In the text</b>‘' + esc(c.highlight) + '’</div>' : '') +
  '</div>';
}

function wireShow() {
  $('board').querySelectorAll('.rd-show[data-s]').forEach(function (b) {
    b.onclick = function (e) { e.stopPropagation(); showAnswer(+b.dataset.s); };
  });
}
/* PART 7 · THE STATEMENT IN HAND (25 Nov 2026). On the Sections page the statement being
   worked on stays in view with its letters, pinned above the toggle: read a section, tap its
   letter, and the next open statement takes its place. On the Statements page the one in
   hand is marked, and tapping any statement takes it in hand. */
function paintCarry() {
  var box = $('rdCarry'); if (!box) return;
  document.querySelectorAll('.rd-st').forEach(function (r) { r.classList.toggle('inhand', +r.dataset.i === cur7 && !marked); });
  /* what is pinned: Part 7 its statement and letters on the Sections page; Part 5 its question
     on the Text page; Part 6 its gap, and the words just before it, on the Sentences page */
  var where = MATCH ? 'full' : GAPPED ? 'one' : 'full';
  if (view !== where || marked) { box.hidden = true; box.innerHTML = ''; fitPins(); return; }
  box.hidden = false;
  if (MATCH) {
    var q = T().questions[cur7]; if (!q) { box.hidden = true; return; }
    box.innerHTML = '<div class="rd-carry-q"><b>' + esc(q.number != null ? q.number : cur7 + 1) + '</b>' + esc(q.question) + '</div>' +
      '<div class="rd-carry-l">' + letters().map(function (L) {
        return '<button type="button" class="rd-pick' + (answers[cur7] === L ? ' chosen' : '') + '" data-l="' + L + '">' + L + '</button>'; }).join('') + '</div>';
    box.querySelectorAll('[data-l]').forEach(function (b) { b.onclick = function () { choose(cur7, b.dataset.l); }; });
  } else if (GAPPED) {
    var para = T().text.filter(function (x) { return x.indexOf('{' + (cur7 + 1) + '}') > -1; })[0] || '';
    var before = para.split('{' + (cur7 + 1) + '}')[0].replace(/\{\d+\}/g, '').trim();
    var tail = before.length > 90 ? '\u2026' + before.slice(-90).replace(/^\S*\s/, '') : before;
    box.innerHTML = '<div class="rd-carry-q"><b>Gap ' + (cur7 + 1) + '</b>' + (tail ? esc(tail) + ' <span class="rd-carry-gap">___</span>' : 'Which sentence fits?') + '</div>' +
      (answers[cur7] !== undefined && !shown[cur7] ? '<button class="rd-show" type="button" data-s="' + cur7 + '">Check</button>' : '');
  } else {
    var c = cards()[cur7]; if (!c || !sawQs) { box.hidden = true; box.innerHTML = ''; fitPins(); return; }
    box.innerHTML = '<div class="rd-carry-q"><b>Question ' + (cur7 + 1) + '</b>' + esc(c.question) + '</div>';
  }
  box.querySelectorAll('.rd-show[data-s]').forEach(function (b) { b.onclick = function () { showAnswer(+b.dataset.s); }; });
  fitPins();
}
/* the toggle (and the statement in hand) are pinned just above the bar: one tap away, always */
function fitPins() {
  var bar = $('bar'), vr = document.querySelector('.viewrow');
  if (bar) document.documentElement.style.setProperty('--rd-bar-h', bar.offsetHeight + 'px');
  if (vr) document.documentElement.style.setProperty('--rd-pin-h', vr.offsetHeight + 'px');
}
function paintBar() {
  wireShow();
  var n = count();
  var all = true;
  for (var z = 0; z < n; z++) if (answers[z] === undefined) all = false;
  var one = false;   /* (26 Nov 2026) two pages, no question-by-question stepping */
  ['btnPrev','btnNext'].forEach(function (id) { $(id).style.display = one ? '' : 'none'; });
  $('btnPrev').disabled = qi === 0;
  $('btnNext').disabled = qi === n - 1;
  var left = n - Object.keys(answers).length;
  $('btnSubmit').disabled = !all || marked;
  $('btnSubmit').textContent = marked ? 'Marked'
    : (left > 0 ? left + ' to go' : 'Submit');   /* one footer (26 Nov 2026): the count alone until it can be pressed */
  keepBar();
}

/* KEEP (11 Dec 2026, the owner: "clear, delete, save, retrieve… the same with tests in Use of English and Reading"):
   at the end of the card, once a text has answers or one is kept, the Keep bar (tools/keep.js): Saved 12:04, Save,
   Clear (with Undo) and Saved texts, every text of this Part left half-done, each with Open › and Delete. */
function keptTexts() {
  var out = [];
  BANKS.forEach(function (b, i) { var d = b && draftLoad(i); if (!d) return;
    var n = Object.keys(d.a || {}).length;
    out.push({ id: String(i), title: 'Text ' + (i + 1) + (b.title ? ' \u00b7 ' + b.title : ''), sub: n + ' answered', at: d.at || 0, here: i === bi }); });
  return out;
}
function keepBar() {
  if (DRILL || marked || !window.Keep) return;
  var card = $('board').querySelector('.mc-card'); if (!card) return;
  var old = card.querySelector('.kp'); if (old) old.remove();
  if (!Object.keys(answers).length && !keptTexts().length) return;
  Keep.bar(card, {
    list: 'Saved texts', noun: 'text', hint: 'Texts of this Part you started and have not submitted. Open one to carry on.',
    items: keptTexts,
    at: function () { var d = draftLoad(bi); return d && d.at || 0; },
    has: function () { return Object.keys(answers).length > 0; },
    save: function () { draftSave(); },
    clear: function () {
      var o = { a: answers, s: shown, c: checked, t: tried };
      answers = {}; shown = {}; checked = {}; tried = {}; draftDrop(bi); render();
      return function () { answers = o.a; shown = o.s; checked = o.c; tried = o.t; render(); };
    },
    open: function (id) { openText(+id); window.scrollTo(0, 0); },
    del: function (id) { draftDrop(+id); if (+id === bi) { answers = {}; shown = {}; checked = {}; tried = {}; } render(); }
  });
}

/* ── THE CHOICE CARD ────────────────────────────────────────────────────
   A modal rather than a tooltip, and the reason is measured: a Part 5
   option is a whole sentence — median 39 characters, longest 58 — where a
   Use of English option is one word. Four of these will not sit beside a
   gap on a phone. Part 7's options are single letters and go back to the
   tooltip. The container follows the length of the option. */
function openSheet(i) {
  if (marked) return;
  var c = cards()[i];
  $('rdKick').textContent = 'Question ' + (i + 1);
  $('rdQ').textContent = c.question;
  $('rdOpts').innerHTML = c.choices.map(function (o, k) {
    return '<button class="rd-opt' + (answers[i] === k ? ' chosen' : '') +
      '" type="button" data-k="' + k + '"><span class="let">' + LETTER[k] +
      '</span><span>' + esc(o) + '</span></button>';
  }).join('');
  $('rdOpts').querySelectorAll('.rd-opt').forEach(function (b) {
    b.onclick = function () { choose(i, +b.dataset.k); };
  });
  $('rdSheet').classList.add('show');
}
/* ── THE SENTENCE BANK ───────────────────────────────────────────────────
   Part 6's options are the longest in the product: median 82 characters,
   longest 133. So a modal, for the same measured reason as Part 5 — four
   of those will not sit beside a gap on a phone, let alone seven.

   What it borrows from Similar Words is the BEHAVIOUR, not the layout. A
   sentence already placed at another gap is struck through and left in
   position, never removed. Removing it would reflow the list under the
   thumb and, worse, would hide the thing the student is meant to be
   doing: counting what is left. Elimination is half of Part 6, and it
   only works if the field is visibly narrowing.

   The distractor is the seventh sentence and is never anyone's answer.
   Nothing in this card says which one it is — finding that out by
   exhausting the others is the exercise. */
function openBank(i) {
  if (marked) return;
  var t = T(), spent = usedBy(i);
  /* The example's sentence is spent before the student starts — it is
     already printed in the passage, and offering it would make one of the
     eight a free elimination. */
  if (t.example) spent[t.example.sentence] = true;
  $('rdKick').textContent = 'Gap ' + (i + 1);
  $('rdQ').textContent = 'Which sentence fits?';
  $('rdOpts').innerHTML = t.sentences.map(function (sen, k) {
    var used = !!spent[k];
    return '<button class="rd-opt' + (answers[i] === k ? ' chosen' : '') +
      (used ? ' used' : '') + '" type="button" data-k="' + k + '"' +
      (used ? ' disabled' : '') + '>' +
      '<span class="let">' + L6(k) + '</span><span>' + esc(sen) + '</span></button>';
  }).join('');
  $('rdOpts').querySelectorAll('.rd-opt:not([disabled])').forEach(function (b) {
    b.onclick = function () { choose(i, +b.dataset.k); };
  });
  var sb = document.createElement('button'); sb.type = 'button'; sb.className = 'rd-show'; sb.textContent = 'Check';
  sb.onclick = function () { showAnswer(i); }; if (answers[i] !== undefined) $('rdOpts').appendChild(sb);   /* never before a first try */
  $('rdSheet').classList.add('show');
}

function closeSheet() { $('rdSheet').classList.remove('show'); }

function choose(i, k) {
  /* Part 7 letters are NOT a closed set: a section can answer several
     statements, and often does. So no sentence is displaced, and nothing
     is struck through. Only Part 6 has a closed set. */
  if (GAPPED) {
    for (var g in answers) if (answers[g] === k) delete answers[g];
  }
  answers[i] = k;
  { var nx = -1; for (var z = 1; z <= count(); z++) { var j = (i + z) % count(); if (answers[j] === undefined) { nx = j; break; } } cur7 = nx > -1 ? nx : i;
    /* Part 5, one at a time: his choice shows for a moment on its question, then the next open one comes */
    if (!MATCH && !GAPPED && view === 'one' && QMODE === 'one' && nx > -1) { var to = cur7; cur7 = i; setTimeout(function () { if (cur7 === i && view === 'one' && QMODE === 'one') { cur7 = to; render(); } }, 550); } }
  sfx('tick');
  closeSheet();
  render();
  /* Part 7 shows every statement at once, so there is nothing to advance
     to — moving the page under a student who is working down a list would
     lose their place. */
  if (MATCH) return;
  /* Per question, answering moves you on: each chunk is self-contained,
     so there is no context to take away — unlike a Use of English passage,
     where the gaps lean on each other and the card waits. */
  /* (26 Nov 2026) no page moves under the pupil: the next open question is simply in hand */
}

/* ── MARKING ────────────────────────────────────────────────────────────
   Reading Parts 5 and 6 are worth TWO marks a question in the real exam;
   Part 7 is worth one. Scoring every part out of one makes a Reading
   percentage mean something Cambridge does not mean by it, so the weight
   comes from the config rather than being assumed. */
/* PRACTISED TEXTS (16 Nov 2026): the full tests share their texts with the practice pages, so a text marked here is noted, and the full test can say its score will read high. */
function seenMark(file, idx){ try { var k=String(file||'').split('/').pop()+'#'+idx, s=JSON.parse(localStorage.getItem('intuity.seen.v1')||'{}')||{}; s[k]=Date.now(); localStorage.setItem('intuity.seen.v1', JSON.stringify(s)); } catch (e) {} }
function submit() {
  var n = count();
  var idx = []; for (var z = 0; z < n; z++) idx.push(z);
  if (marked || !idx.every(function (i) { return answers[i] !== undefined; })) return;
  marked = true; draftDrop(bi);
  var second = retrying; retrying = false; SECOND = second;
  if (!second && !DRILL && CFG.path) seenMark(CFG.path(bi + 1), '');
  var got = idx.filter(isRight).length;
  if (!second) skRecord(idx);
  var w = CFG.marksPerQuestion || 1;
  /* 11 Nov 2026: every checked question feeds the Reading bar on the review's data screen */
  /* 12 Nov 2026: a Part 5 question also becomes a review card that trains the
     skill itself: the sentence that proves the answer, and which option it proves.
     (Parts 6 and 7 need their whole text, so they only score.) */
  var logged = false;
  try { if (!second && window.Be2 && Be2.answer && !GAPPED && !MATCH) idx.forEach(function (i) {
    var c = cards()[i]; if (!c || !c.highlight || !c.choices) return;
    Be2.answer('reading-part5', { id: c._rid || ('p5-' + bi + '-' + i), prompt: c.highlight, ask: c.question + ' The words above give the answer.',
      opts: c.choices.map(String), answer: c.choices[c.answer], given: c.choices[answers[i]] || '', correct: isRight(i),
      rule: c.why || '', href: location.pathname });
    logged = true; }); } catch (e) {}
  try { if (!second && !logged && window.Be2 && Be2.score) idx.forEach(function (i) { Be2.score('reading', isRight(i)); }); } catch (e) {}
  render();

  var pct = Math.round(got / n * 100);
  $('ovEm').textContent    = pct === 100 ? '\uD83C\uDFC6' : pct >= 75 ? '\uD83C\uDF89' : pct >= 50 ? '\uD83D\uDC4D' : '\uD83D\uDCDA';
  $('ovTitle').textContent = pct === 100 ? 'Perfect' : pct >= 75 ? 'Strong' : pct >= 50 ? 'Getting there' : 'Keep going';
  $('ovScore').textContent = (second ? 'Second try \u00b7 ' : '') + (got * w) + ' / ' + (n * w) + ' marks \u00b7 ' + pct + '%';
  if (!second) firstTry = (got * w) + ' / ' + (n * w) + ' marks';
  $('ovBars').innerHTML = idx.map(function (i) {
    return '<div class="ov-bar ' + (isRight(i) ? 'ok' : 'no') + '"></div>';
  }).join('');

  var missed = idx.filter(function (i) { return !isRight(i); });
  if (MATCH) {
    $('ovMiss').innerHTML = missed.length
      ? '<div class="ov-miss-h">Worth another look</div>' + missed.map(function (i) {
          var q = T().questions[i];
          return '<div class="ov-miss-i">' + (q.number != null ? q.number : i + 1) +
            ' \u00b7 ' + (shown[i] ? (tried[i] !== undefined ? '<span class="ov-was">' + esc(tried[i]) + '</span> checked' : 'shown') : '<span class="ov-was">' + esc(answers[i]) + '</span>') + ' \u2192 <b>' + esc(rightFor(i)) + '</b>' +
            '<span class="ov-miss-w">' + esc(q.question) + '</span>' +
            /* the evidence was in all 150 questions' data and never shown (3 Nov 2026) */
            (q.why ? '<span class="ov-miss-w">Evidence: ' + esc(q.why) + '</span>' : '') + '</div>';
        }).join('')
      : '';
  }
  var opts = function (i) { return GAPPED ? T().sentences : cards()[i].choices; };
  if (MATCH) { finishScore(got, n, pct); return; }
  $('ovMiss').innerHTML = missed.length
    ? '<div class="ov-miss-h">Worth another look</div>' + missed.map(function (i) {
        var o = { i:i, c: GAPPED ? {} : cards()[i] };
        return '<div class="ov-miss-i">' + String(i + 1).padStart(2, '0') + ' \u00b7 ' + (shown[i] ? (tried[i] !== undefined ? '<span class="ov-was">' + esc(opts(i)[tried[i]]) + '</span> checked' : 'shown') : '<span class="ov-was">' +
          esc(opts(i)[answers[i]]) + '</span>') + ' \u2192 <b>' + esc(opts(i)[rightFor(i)]) + '</b>' +
          /* Neutral label, because half of these are glosses rather than
             quotations and "the text says" would be false for those. */
          (o.c.highlight ? '<span class="ov-miss-w">Evidence: ' + esc(o.c.highlight) + '</span>' : '') +
          '</div>';
      }).join('')
    : '';
  finishScore(got, n, pct);
}

/* The last three lines of submit(), shared — MATCH writes its own review
   list and then needs exactly this. */
var SECOND = false;
function finishScore(got, n, pct) {
  if (!SECOND) saveScore(pct);
  else try { $('ovMiss').insertAdjacentHTML('afterbegin', '<p class="ov-again" style="margin:0 0 .8rem">Your first try, ' + esc(firstTry) + ', stays your score. This text still comes back tomorrow.</p>'); } catch (e) {}
  /* TRY THE NOT YET (28 Nov 2026) */
  var left = 0; for (var q = 0; q < n; q++) if (!isRight(q)) left++;
  $('ovAgain').hidden = !left; $('ovAgain').textContent = 'Try the ' + left + ' not yet';
  $('ov').classList.add('show');
  /* 11 Nov 2026 (the four-way report): the results card plays out. Each bar
     lights up in turn with a tick, then the longest run of right answers and
     a best per text kept on the phone; a perfect text gets the fireworks. */
  var line = '';
  try {
    if (window.CheckReward && !SECOND) {   /* a second try keeps no best */
      var bars = [].slice.call(document.querySelectorAll('#ovBars .ov-bar')), ok = [];
      for (var i = 0; i < n; i++) ok.push(isRight(i));
      line = CheckReward.play({ els: bars, ok: ok, first: ok.map(function () { return true; }), dots: null,
        score: got, total: n, key: 'reading.p' + (CFG.part || 0) + '.' + bi, at: $('ovScore') });
    } else sfx(pct === 100 ? 'fanfare' : 'bowlLow');
  } catch (e) { sfx(pct === 100 ? 'fanfare' : 'bowlLow'); }
  var el = $('ovBest'); if (!el) { el = document.createElement('div'); el.id = 'ovBest'; el.className = 'cr-line'; el.style.textAlign = 'center'; $('ovScore').insertAdjacentElement('afterend', el); }
  el.innerHTML = line;
}

/* ── A MISSED TEXT COMES BACK (3 Nov 2026, from the audit) ──────────────
   Reading offered each text once and forgot it. A text finished below 100%
   is now due again TOMORROW (a day's gap, the Ring's rule): its tab wears a
   caramel dot and the page opens on it. A clean read clears it. Kept on this
   device only, like every other score. */
var DUEKEY = 'be2.reading.due.p' + (CFG.part || 0);
function day(off) { var d = new Date(); d.setDate(d.getDate() + (off || 0));
  return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
function dueMap() { try { return JSON.parse(localStorage.getItem(DUEKEY) || '{}') || {}; } catch (e) { return {}; } }
function isDue(i) { if (DRILL) return false; var d = dueMap()[i]; return !!d && d <= day(0); }
function setDue(pct) {
  try { var m = dueMap(); if (pct < 100) m[bi] = day(1); else delete m[bi]; localStorage.setItem(DUEKEY, JSON.stringify(m)); } catch (e) {}
}
(function () { try { var st = document.createElement('style');
  st.textContent = '#setTabs .vtab .pct{font-family:var(--f-mono,ui-monospace,monospace);font-size:.82em;opacity:.7;margin-left:.3em;letter-spacing:0}' +
    '#setTabs .vtab .due-dot{display:inline-block;width:6px;height:6px;border-radius:50%;background:#C2956E;margin-left:.4em;vertical-align:middle}' +
    '.ov-again{margin:.8rem 0 0;font-size:.82rem;color:var(--poster-body,#5C5852);text-align:center}';
  document.head.appendChild(st); } catch (e) {} })();

function saveScore(pct) {
  try { var sk = skPanel(); if (sk) $('ovMiss').insertAdjacentHTML('afterbegin', sk); } catch (e) {}
  if (DRILL) return;
  setDue(pct);
  if (pct < 100) { try { $('ovMiss').insertAdjacentHTML('beforeend', '<p class="ov-again">This text comes back tomorrow: read it again then.</p>'); } catch (e) {} }
  if (!CFG.scoreKey) return;
  try {
    var all = JSON.parse(localStorage.getItem(CFG.scoreKey) || '{}');
    all[bi] = pct;
    localStorage.setItem(CFG.scoreKey, JSON.stringify(all));
  } catch (e) {}
  try { paintTexts(); } catch (e) {}   /* the tab shows its score at once */
}

/* ── WIRING ─────────────────────────────────────────────────────────── */
$('btnSubmit').onclick = submit;
$('btnPrev').onclick = function () { if (qi > 0) { qi--; render(); } };
$('btnNext').onclick = function () { if (qi < count() - 1) { qi++; render(); } };
$('prevSet').onclick = function () { if (qi > 0) { qi--; render(); } };
$('nextSet').onclick = function () { if (qi < count() - 1) { qi++; render(); } };
$('rdClose').onclick = closeSheet;
$('rdSheet').addEventListener('click', function (e) { if (e.target === $('rdSheet')) closeSheet(); });
addEventListener('keydown', function (e) { if (e.key === 'Escape') closeSheet(); });

$('ovClose').onclick = function () { $('ov').classList.remove('show'); };
$('ovAgain').onclick = function () {
  for (var q = 0; q < count(); q++) if (!isRight(q)) { delete answers[q]; delete shown[q]; delete checked[q]; delete tried[q]; }
  $('ov').classList.remove('show'); marked = false; retrying = true; qi = 0; render();
};
$('ovNext').onclick = function () {
  if (DRILL) { location.href = location.pathname; return; }
  $('ov').classList.remove('show');
  var next = BANKS.findIndex(function (b, i) { return b && i > bi; });
  openText(next > -1 ? next : BANKS.findIndex(function (b) { return b; }));
};

/* switch page in code (Part 6's gap and sentence taps); `at` scrolls the text to a gap */
function setView(v, at) {
  if (v === view) { render(); return; }
  PLACE[view + bi] = window.scrollY;
  view = v; closeSheet();
  document.querySelectorAll('.viewbtn').forEach(function (x) { x.classList.toggle('active', x.dataset.view === v); });
  render();
  var g = at != null ? document.querySelector('.rd-gap[data-i="' + at + '"]') : null;
  if (g) { try { g.scrollIntoView({ block: 'center' }); } catch (e) {} } else window.scrollTo(0, PLACE[view + bi] || 0);
}
document.querySelectorAll('.viewbtn').forEach(function (b) {
  b.onclick = function () {
    if (b.classList.contains('active')) return;
    document.querySelectorAll('.viewbtn').forEach(function (x) { x.classList.remove('active'); });
    b.classList.add('active');
    /* 25 Nov 2026 (the owner: the exam's two pages, one tap apart): each page keeps its place,
       like a finger in a book; the question in hand is not reset */
    PLACE[view + bi] = window.scrollY;
    view = b.dataset.view; closeSheet(); render();
    window.scrollTo(0, PLACE[view + bi] || 0);
  };
});

(function () {
  var b = $('mute'); if (!b) return;
  function paint() {
    var on = !window.SFX || SFX.isOn();
    b.textContent = on ? '\uD83D\uDD0A' : '\uD83D\uDD07';
    b.classList.toggle('off', !on);
  }
  b.onclick = function () { if (window.SFX) SFX.toggle(); paint(); };
  paint();
})();

function syncHeader() {
  var h = document.querySelector('.header');
  if (h) document.documentElement.style.setProperty('--header-h', h.offsetHeight + 'px');
}
addEventListener('resize', syncHeader);
addEventListener('orientationchange', function () { setTimeout(syncHeader, 120); });
if (document.fonts && document.fonts.ready) document.fonts.ready.then(syncHeader);
if (window.ResizeObserver) {
  var hh = document.querySelector('.header');
  if (hh) new ResizeObserver(syncHeader).observe(hh);
}
syncHeader();
})();

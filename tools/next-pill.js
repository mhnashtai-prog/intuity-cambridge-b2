/* NEXT PILL (29 Nov 2026, the owner: "we have an armoury of clever pages… there must be a system
   where kids can see that the app is smarter than they might perceive", without clutter)

   One quiet pill at the END of something, never at the start (the start belongs to the pendulum):
   on a results card, a game's summary, the end of a Full answer. One pill, chosen here, never a
   menu. It offers another page on the same material ("Memorise it · Storyboard" on this task),
   and it names the kind of thinking first (Memorise it, Check your memory, Speed it up, Play it,
   Understand it, Do it with a friend, Write your own, Find the evidence, Drill it), so pupils learn
   that the app has several ways to practise and what each one is for.

   Which page: the first of the page's offers that the pupil has never opened (be2.visits.v1, the
   same record Your board reads), so the armoury shows itself one pill at a time; once all are
   opened, they take turns by the day. Never on the full tests, never on the home page.

   Where: inside any results dialog this page opens (as the Tell us pill finds it), or in an element
   with data-next-slot the page sets itself. The map below is the whole system: one entry per page. */
(function () {
  'use strict';
  if (window.NextPill) return;
  var L = location, path = L.pathname, Q = new URLSearchParams(L.search);
  if (/\/full-test\/|^\/(index\.html)?$|\/review\.html$/.test(path)) return;

  var TASKS = { essays: 'essays', emails: 'emails', articles: 'articles', reviews: 'reviews', reports: 'reports', narrative: 'story', story: 'story' };
  var GAMES_TYPES = { essays: 1, emails: 1, reviews: 1, reports: 1 };      /* Writing's games have these four texts */
  function writingTask() {
    var t = Q.get('task') || Q.get('type'), m = /\/skills\/writing\/(essays|emails|articles|reviews|reports|narrative)\//.exec(path);
    return TASKS[t] || (m && TASKS[m[1]]) || null;
  }
  function grammarTopic() {
    var m = /\/grammar-rules\/([a-z-]+?)-(rules|gapfill|decide|forge|rush)\.html$/.exec(path);
    if (/tenses-defuse/.test(path)) return Q.get('topic') || 'tenses';
    if (m && /^tenses$/.test(m[1]) && /forge|rush/.test(m[2])) return 'tenses';
    return m ? m[1] : (Q.get('topic') || null);
  }
  var SKIP_TOPICS = { 'phrasal-verbs': 1, collocations: 1 };                 /* vocabulary pages that borrow the grammar files */

  /* each offer: [verb, name, url] */
  function storyboard(k) { return ['Memorise it', 'Storyboard', '/skills/writing/games/essay-games-staged.html?game=story' + (GAMES_TYPES[k] ? '&type=' + k : '')]; }
  function puzzle(k) { return ['Rebuild it', 'Puzzle', '/skills/writing/games/essay-games-staged.html?game=puzzle' + (GAMES_TYPES[k] ? '&type=' + k : '')]; }
  function recall(k) { return ['Check your memory', 'Gap-fill', '/skills/writing/expressions-gapfill.html?task=' + k]; }   /* 8 Dec 2026: Recall retired, the Gap-fill does its job */
  function write(k) { return ['Write your own', 'Write it', '/skills/writing/write.html?task=' + k]; }
  /* 1 Dec 2026 (the owner): Formal or informal?, the register swipe, for the formal tasks */
  function register(k) { return ['Spot the register', 'Revision', '/skills/writing/revision.html?task=' + k]; }   /* 8 Dec 2026: the ladder retired; Revision's deck has Formal or informal? */
  var DICTATION = ['Do it with a friend', 'Dictation', '/skills/writing/dictation.html'];
  var DAILY = ['Remember it', 'Daily 5', '/review.html'];
  function defuse(t) { return ['Speed it up', 'Defuse', '/skills/grammar-rules/tenses-defuse.html' + (t && t !== 'tenses' ? '?topic=' + t : '')]; }
  function rules(t) { return ['Understand it', 'the Rules', '/skills/grammar-rules/' + t + '-rules.html?mode=explore']; }
  function board(t) { return ['Play it', 'Challenge', '/skills/challenge/challenge.html?board=1&topic=' + t]; }
  var UOE = { 1: ['multiple-choice/master-part1.html', 'uoe-part1'], 2: ['gap-fill/master-part2.html', 'uoe-part2'],
              3: ['word-formation/word-families.html', 'word-formation'], 4: ['word-transformation/master-part4.html', 'uoe-part4'] };
  function uoe(n) { var u = UOE[n], m = '/skills/use-of-english/' + u[0];
    return [['Drill it', 'one sentence at a time', m + '?mode=practice'], ['Play it', 'the Part ' + n + ' board', '/skills/challenge/challenge.html?board=1&section=vocabulary&topic=' + u[1]], ['Understand it', 'Learn', m + '?mode=explore']]; }
  function reading(n) { var lab = '/skills/reading/reading-lab.html?part=' + n;
    return [['Find the evidence', 'Drill 5', lab + '&mode=drill'], ['Speed it up', '60 seconds', lab + '&mode=game'], ['Understand it', 'the method', lab + '&mode=learn']]; }

  function offers() {
    var k = writingTask(), t, n, m;
    /* WRITING */
    if (/\/skills\/writing\/[a-z]+\/[a-z]+-sample\.html$/.test(path) && k) return [storyboard(k), DICTATION, write(k)];
    if (/\/skills\/writing\/write\.html$/.test(path) && k) return (k === 'essays' || k === 'reports') ? [recall(k), register(k), storyboard(k), DICTATION] : [recall(k), storyboard(k), DICTATION];
    if (/\/skills\/writing\/(expressions-gapfill|practice)\.html$/.test(path) && k) return (k === 'essays' || k === 'reports') ? [register(k), write(k), storyboard(k), DICTATION] : [write(k), storyboard(k), DICTATION];
    if (/\/skills\/writing\/games\/essay-games-staged\.html$/.test(path)) { var ty = TASKS[Q.get('type')] || 'essays';
      return [DICTATION, write(ty), recall(ty)]; }
    if (/\/skills\/writing\/dictation\.html$/.test(path)) { var dk = (function () { try { return TASKS[JSON.parse(sessionStorage.getItem('be2.dictation.last') || '""')] || 'essays'; } catch (e) { return 'essays'; } })();
      return [storyboard(dk), recall(dk), write(dk)]; }
    if (/\/skills\/writing\/the-question\.html$/.test(path)) return [DICTATION, storyboard('essays'), DAILY];
    /* SPEAKING: the review after a Part (29 Nov 2026, two experts' second walk-through) */
    if (/\/skills\/speaking\/test\.html$/.test(path)) { n = Math.max(1, Math.min(4, +Q.get('part') || 1));
      return [['Drill it', 'Sort it', '/skills/speaking/sort.html?part=' + n], ['Play it', 'the Part ' + n + ' game', '/skills/speaking/useful-expressions.html?part=' + n + '&view=play'], DICTATION]; }
    /* GRAMMAR */
    if (/\/grammar-rules\//.test(path) && (t = grammarTopic()) && !SKIP_TOPICS[t]) {
      if (/tenses-defuse/.test(path)) return [rules(t), board(t), DAILY];
      if (/-(forge|rush|decide)\.html$/.test(path)) return [defuse(t), rules(t), board(t)];
      return [defuse(t), board(t), DAILY];
    }
    /* CHALLENGE BOARDS */
    if (/\/challenge\/(challenge|boardgame)\.html$/.test(path)) {
      t = Q.get('topic') || '';
      if ((m = /^writing-(\w+)/.exec(t))) { var wk = { essay: 'essays', email: 'emails', article: 'articles', review: 'reviews', report: 'reports', story: 'story' }[m[1]];
        if (wk) return [storyboard(wk), write(wk), DICTATION]; }
      if ((m = /^uoe-part(\d)$/.exec(t)) || (t === 'word-formation' && (m = [0, 3]))) return uoe(+m[1]).filter(function (o) { return o[0] !== 'Play it'; }).concat([DAILY]);
      if (t && /^[a-z-]+$/.test(t) && !/vocabulary|mixed|^$/.test(t) && !SKIP_TOPICS[t]) return [defuse(t), rules(t), DAILY];
      return [DAILY];
    }
    /* USE OF ENGLISH: a Part's exam text */
    if ((m = /\/use-of-english\/(multiple-choice\/multiple-choice-texts|gap-fill\/gap-fill|word-formation\/word-formation|word-transformation\/word-transformation)\.html$/.exec(path)))
      return uoe({ 'multiple-choice/multiple-choice-texts': 1, 'gap-fill/gap-fill': 2, 'word-formation/word-formation': 3, 'word-transformation/word-transformation': 4 }[m[1]]);
    if ((m = /\/use-of-english\/.*(master-part(\d)|word-families)\.html$/.exec(path))) { n = m[2] ? +m[2] : 3;
      return uoe(n).filter(function (o) { return o[2].split('?')[0] !== path; }).concat([DAILY]); }
    /* READING */
    if ((m = /\/reading\/.*reading-part([567])\.html$/.exec(path))) return reading(+m[1]);
    if (/\/reading\/reading-lab\.html$/.test(path) && (n = +Q.get('part'))) { var here = Q.get('mode');
      return reading(n).filter(function (o) { return o[2].indexOf('mode=' + here) < 0; }).concat([DAILY]); }
    /* VOCABULARY */
    if (/\/similar-words\/|phrasal-verbs/.test(path)) return [DAILY];
    return [];
  }

  /* the first offer never opened; else they take turns by the day */
  function visited() { try { return JSON.parse(localStorage.getItem('be2.visits.v1') || '{}'); } catch (e) { return {}; } }
  /* a page's modes count one by one (Your board's record keeps only the file): this page's own note */
  var MODES = 'be2.nx.modes.v1';
  function modesSeen() { try { return JSON.parse(localStorage.getItem(MODES) || '{}'); } catch (e) { return {}; } }
  (function noteMode() { var md = Q.get('mode'); if (!md) return;
    try { var M = modesSeen(); M[path + '|' + (Q.get('part') || '') + '|' + md] = 1; localStorage.setItem(MODES, JSON.stringify(M)); } catch (e) {} })();
  function keyOf(u) { return window.BE2_MAP && BE2_MAP.keyOf ? BE2_MAP.keyOf(u) : u.split('?')[0]; }
  function choose() {
    var list = offers().filter(function (o) {   /* never the page itself, unless it is another of its modes */
      var u; try { u = new URL(o[2], L.origin); } catch (e) { return false; }
      return u.pathname !== path || (u.searchParams.get('mode') || '') !== (Q.get('mode') || '');
    });
    if (!list.length) return null;
    var V = visited(), M = modesSeen(), fresh = list.filter(function (o) {
      var u = new URL(o[2], L.origin), md = u.searchParams.get('mode');
      var gm = u.searchParams.get('game'); if (gm) { try { return !localStorage.getItem('be2.nx.game.' + gm); } catch (e) { return true; } }
      return md ? !M[u.pathname + '|' + (u.searchParams.get('part') || '') + '|' + md] : !V[keyOf(o[2])]; });
    if (fresh.length) return fresh[0];
    var d = new Date(), day = Math.floor((d - new Date(d.getFullYear(), 0, 0)) / 864e5);
    return list[day % list.length];
  }

  var CSS = '.nx-wrap{display:flex;justify-content:center;margin:14px 0 4px}' +
    '.nx-pill{display:inline-flex;align-items:center;gap:.5rem;max-width:100%;box-sizing:border-box;text-decoration:none;cursor:pointer;' +
    'padding:.62rem .95rem .62rem .8rem;border-radius:999px;background:#fff;color:#14110E;box-shadow:0 0 0 1px rgba(20,17,14,.1),0 2px 8px rgba(20,17,14,.06);' +
    'font:600 .84rem/1.2 Geist,system-ui,sans-serif;-webkit-tap-highlight-color:transparent;min-height:44px}' +
    '.nx-pill i{flex:none;width:14px;height:6px;background:#C2956E;display:inline-block}' +
    '.nx-pill small{font:600 .625rem/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:#7A726A;white-space:nowrap}' +
    '.nx-pill b{font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '.nx-pill:focus-visible{outline:2px solid #C2956E;outline-offset:2px}';
  function style() { if (document.getElementById('nxCss')) return; var s = document.createElement('style'); s.id = 'nxCss'; s.textContent = CSS; document.head.appendChild(s); }
  function pill(o) {
    style();
    var w = document.createElement('div'); w.className = 'nx-wrap';
    var a = document.createElement('a'); a.className = 'nx-pill'; a.href = o[2]; a.target = '_top';
    a.setAttribute('aria-label', 'Next: ' + o[0] + ', ' + o[1]);
    a.innerHTML = '<i aria-hidden="true"></i><small>' + o[0] + '</small><b>' + o[1] + ' ›</b>';
    w.appendChild(a); return w;
  }

  /* ── the places ── */
  var chosen = null;
  function offerIn(host, before) {
    if (!host || host.querySelector('.nx-wrap')) return;
    chosen = chosen || choose(); if (!chosen) return;
    var p = pill(chosen); if (before && before.parentNode === host) host.insertBefore(p, before); else host.appendChild(p);
  }
  function slots() { [].forEach.call(document.querySelectorAll('[data-next-slot]'), function (s) { offerIn(s); }); }
  /* a results card: a visible dialog that reads like an ending (marks, a word for how it went) */
  var ENDING = /(\b\d+½?\s*\/\s*\d+\b|\d+\s*%|\bnot yet\b|\bperfect\b|\bstrong\b|getting there|keep going|stage cleared|text complete|\btime!|defused|your score|well done)/i;
  function dialogs() {
    var vh = innerHeight;
    [].forEach.call(document.querySelectorAll('[role=dialog],[aria-modal=true]'), function (d) {
      if (d.closest('.ri-veil,.hp-ov,.fc-ov,.five-ov') || d.querySelector('.nx-wrap')) return;
      if (/help|tell us|rules?$/i.test(d.getAttribute('aria-label') || '')) return;
      var cs = getComputedStyle(d); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.1 || d.getAttribute('aria-hidden') === 'true' || d.hidden) return;
      var r = d.getBoundingClientRect(); if (r.width < 200 || r.height < vh * 0.3) return;
      if (/gamecard|pickSheet/.test(d.id) || d.querySelector('input:not([type=hidden]),textarea')) return;   /* a game being played, a form */
      if (!ENDING.test(d.innerText || '')) return;
      var host = d.querySelector('[data-next-slot]') || d.querySelector('.ov-btns,.modal-footer,.sum-actions,.actions,.btn-row') || null;
      if (host && host.hasAttribute('data-next-slot')) return offerIn(host);
      if (host) return offerIn(host.parentNode, host.nextSibling);
      offerIn(d.firstElementChild && d.children.length === 1 ? d.firstElementChild : d);
    });
  }
  /* Writing's Full answer: under the text, once it is read to the end */
  function fullAnswer() {
    if (!/-sample\.html$/.test(path)) return;
    var info = document.getElementById('infographic'); if (!info || (info.innerText || '').length < 300) return;   /* a text is on screen */
    var card = info.closest('.content-card,.card,.sample-card,section,main') || info.parentNode;
    if (card.querySelector('.nx-wrap') || (card.nextElementSibling && card.nextElementSibling.classList && card.nextElementSibling.classList.contains('nx-wrap'))) return;
    chosen = chosen || choose(); if (!chosen) return;
    var p = pill(chosen); card.parentNode.insertBefore(p, card.nextSibling);
  }

  var busy = false;
  function scan() { if (busy) return; busy = true; requestAnimationFrame(function () { busy = false; try { slots(); dialogs(); fullAnswer(); } catch (e) {} }); }
  function start() {
    scan();
    new MutationObserver(scan).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class', 'hidden', 'style', 'aria-hidden', 'open'] });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  window.NextPill = { offers: offers, choose: choose, offerIn: offerIn };
})();

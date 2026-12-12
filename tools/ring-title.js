/* THE RING'S NAME ON EVERY PAGE (4 Dec 2026, the owner: "go through all the pages in writing and check the
   subtitles; these should tell the user which tile from the ring is the page connected to").
   Inside a Writing ring (sessionStorage 'intuity.cycle.task', the stops in 'intuity.cycle.stops', written by
   skills/writing/cycle.html), the header's subtitle names the stop in the ring's own words, as Speaking's do
   (tools/speaking-foot.js): "Writing · 05 Exercises". The back link already names the task (← Essays).
   A page one step inside a stop wears its stop's name too (Recall is 05 Exercises, the Plan is 07 Write,
   Challenge 1 and 2 are 06 Games). Outside a ring, on another task's page, or in a frame, nothing changes.
   Loaded by tools/be2-brand.js, and directly on the writing pages that do not load it. */
(function () {
  'use strict';
  if (window.__ringTitle) return; window.__ringTitle = 1;
  if (window.top !== window) return;
  var task, stops, P = new URLSearchParams(location.search), path = location.pathname;
  if (!/^\/skills\/(writing|challenge)\//.test(path)) return;
  try {
    if (localStorage.getItem('intuity.cycle') === '0') return;
    task = sessionStorage.getItem('intuity.cycle.task');
    stops = JSON.parse(sessionStorage.getItem('intuity.cycle.stops') || 'null');
  } catch (e) { return; }
  if (!task || !stops || stops.task !== task || !stops.list) return;
  /* the page must be this task's, when it names one */
  var TOPIC = { essay: 'essays', email: 'emails', article: 'articles', review: 'reviews', story: 'story', report: 'reports' };
  var mine = P.get('task') || P.get('type') || '';
  var tm = /^writing-(\w+)/.exec(P.get('topic') || ''); if (!mine && tm) mine = TOPIC[tm[1]] || '';
  if (/^skills\/challenge/.test(path.slice(1)) && !tm) return;   /* a board of another area */
  if (mine === 'narrative') mine = 'story';
  if (mine && TOPIC[mine]) mine = TOPIC[mine];
  if (mine && ['essays', 'emails', 'articles', 'reviews', 'story', 'reports'].indexOf(mine) < 0) mine = '';   /* ?type=fa,op… names card sets, not a task */
  if (mine && mine !== task) return;

  var at = -1;
  stops.list.forEach(function (s, i) { if (at < 0) { try { if (new URL(s[1], location.origin).pathname === path) at = i; } catch (e) {} } });
  if (at < 0) {
    /* pages one step inside a stop, by the stop's name (the ring's stop names do not change) */
    var INSIDE = [
      ['Watch', /\/writing\/(watch|how-essay|how-answer)\.html$/],
      ['Samples', /\/writing\/samples\.html$/],   /* 10 Dec 2026: 01 Samples, a stop of its own again */
      ['Models', /\/writing\/(build|cue-cards-print|five)\.html$/],   /* 11 Dec 2026: 5 sentences is a tab of 02 Models */
      ['Useful expressions', /\/writing\/(phrases|useful-expressions|essays\/essay-model|emails\/email-model|articles\/article-model|reviews\/reviews-cards|reports\/reports-cards|narrative\/narrative-cards)\.html$/],   /* 8 Dec 2026: the Model page's Useful expressions is 03 */
      ['Exercises', /\/writing\/(practice|expressions-gapfill)\.html$/],   /* 7 Dec 2026: 5 sentences moved to Exercises; 8 Dec the Gap-fill */
      ['Games', /\/writing\/games\/|\/challenge\/(challenge|boardgame)\.html$|\/writing\/dictation\.html$/],   /* 12 Dec 2026: Dictation is 05 Games' fourth tab */
      ['Write', /\/writing\/(write\.html|[a-z]+\/[a-z]+-plan\.html)$/]
    ];
    INSIDE.some(function (x) { if (!x[1].test(path)) return false;
      stops.list.forEach(function (s, i) { if (at < 0 && s[0] === x[0]) at = i; }); return true; });
  }
  if (at < 0) return;
  var want = 'Writing · ' + (at < 9 ? '0' : '') + (at + 1) + ' ' + stops.list[at][0];

  window.RING_SUB = want;   /* tools/writing-roof.js keeps its subtitle to this, so the two never pull against each other */
  var SEL = '.app-subtitle, .rf-sub, #pageSubtitle, #ccSub, .cc-sub, .wr-fixed > span';   /* the Model pages' header is drawn by writing-chrome.js */
  function title() {
    [].forEach.call(document.querySelectorAll(SEL), function (t) {
      if (t.textContent !== want) t.textContent = want;
      /* a page that writes its own subtitle later (after its data loads) is put back to the stop's name, a few times at most */
      if (!t.__ringWatch && window.MutationObserver) { t.__ringWatch = 1; var n = 0;
        new MutationObserver(function () { if (t.textContent !== want && ++n < 40) t.textContent = want; }).observe(t, { childList: true, characterData: true, subtree: true }); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', title); else title();
  addEventListener('load', function () { title(); setTimeout(title, 500); setTimeout(title, 1500); setTimeout(title, 3000); });
})();

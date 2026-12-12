/* WRITING · ONE FOOTER FOR A TASK'S PAGES (25 Nov 2026)
   The owner, after Speaking: a task tile opens its practice at once (the question page,
   then Plan, Model, Guided, Write it: the step track), and the task's clever pages are
   footer pills, the same four everywhere, as in Speaking:
     Practise · Learn · Drill · Game (27 Nov 2026: one set of words on every menu; Learn opens Basics, Drill opens Exercises)
   The task comes from the page (data-writing, ?task=, ?type=, the challenge's topic or the
   folder); the pill of the page you are on is lit. No pill leads to another task.
   The step track (writing-chrome.js, .wr-foot) sits just above this footer. */
(function () {
  'use strict';
  var Q = {
    essays:  '/skills/writing/essays/essay-question.html',
    emails:  '/skills/writing/emails/email-question.html',
    articles:'/skills/writing/articles/article-question.html',
    reviews: '/skills/writing/reviews/review-question-selector.html',
    reports: '/skills/writing/reports/report-question-selector.html',
    story:   '/skills/writing/narrative/narrative-question.html'
  };
  /* 25 Nov 2026 (the owner): the ring opens Basics; Practise opens the track at its first step, the Model */
  var MODEL = { essays:'/skills/writing/essays/essay-model.html', emails:'/skills/writing/emails/email-model.html', articles:'/skills/writing/articles/article-model.html',
    reviews:'/skills/writing/reviews/reviews-cards.html', reports:'/skills/writing/reports/reports-cards.html', story:'/skills/writing/narrative/narrative-cards.html' };
  /* the Practise track's steps, for Write it (the same as writing-chrome.js GENRES) */
  var STEPS = {
    essays:   [['model','/skills/writing/essays/essay-model.html'],['question','/skills/writing/essays/essay-question.html'],['plan','/skills/writing/essays/essay-plan.html'],['sample','/skills/writing/essays/essay-sample.html'],['write']],
    emails:   [['model','/skills/writing/emails/email-model.html'],['question','/skills/writing/emails/email-question.html'],['plan','/skills/writing/emails/email-plan.html'],['sample','/skills/writing/emails/email-sample.html'],['write']],
    articles: [['model','/skills/writing/articles/article-model.html'],['question','/skills/writing/articles/article-question.html'],['sample','/skills/writing/articles/article-sample.html'],['write']],
    reviews:  [['model','/skills/writing/reviews/reviews-cards.html'],['question','/skills/writing/reviews/review-question-selector.html'],['plan','/skills/writing/reviews/review-plan.html'],['sample','/skills/writing/reviews/review-sample.html'],['write']],
    reports:  [['model','/skills/writing/reports/reports-cards.html'],['question','/skills/writing/reports/report-question-selector.html'],['plan','/skills/writing/reports/report-plan.html'],['sample','/skills/writing/reports/report-sample.html'],['write']],
    story:    [['model','/skills/writing/narrative/narrative-cards.html'],['question','/skills/writing/narrative/narrative-question.html'],['sample','/skills/writing/narrative/narrative-sample.html'],['write']]
  };
  var TOPIC = { essays:'essay', emails:'email', articles:'article', reviews:'review', reports:'report', story:'story' };
  var NAME = { essays:'Essay', emails:'Email', articles:'Article', reviews:'Review', reports:'Report', story:'Story' };
  var PRINT = { fa:'essays', op:'essays', ad:'essays', ps:'essays', ce:'essays', st:'essays', ar:'articles', rv:'reviews', rp:'reports', sy:'story' };

  function taskOf() {
    var P = new URLSearchParams(location.search), path = location.pathname, b = document.body;
    var k = (b && b.getAttribute('data-writing')) || P.get('task') || P.get('type') || '';
    if (Q[k]) return k;
    if (k === 'narrative') return 'story';
    var t = (P.get('type') || '').split(',')[0];
    if (PRINT[t]) return PRINT[t];
    if (/^e[fi]-/.test(t)) return 'emails';
    var m = /^writing-(\w+)/.exec(P.get('topic') || '');
    if (m) for (var x in TOPIC) if (TOPIC[x] === m[1]) return x;
    m = /\/skills\/writing\/(essays|emails|articles|reviews|reports|narrative)\//.exec(path);
    if (m) return m[1] === 'narrative' ? 'story' : m[1];
    return '';
  }
  function hereOf() {
    var path = location.pathname, st = (document.body.getAttribute('data-stage') || '').toLowerCase();
    if (/\/challenge\/challenge\.html$/.test(path)) return 'game';
    if (/\/writing\/(practice|recall)\.html$/.test(path)) return 'exercises';
    if (/\/writing\/(five|build|cue-cards-print|sheet)\.html$/.test(path) || st === 'five' || st === 'generate') return 'basics';
    return 'practise';
  }

  function draw() {
    var k = taskOf(); if (!k || document.querySelector('.wf-foot')) return !!k;
    /* THE CYCLE (1 Dec 2026): a page opened from its task's cycle keeps its own header, track and footer
       (the owner: "they retain their original headers"); only back leads to the cycle */
    var CYC = false;
    try { CYC = localStorage.getItem('intuity.cycle') !== '0' && sessionStorage.getItem('intuity.cycle.task') === k; } catch (e) {}
    var CYCURL = '/skills/writing/cycle.html?task=' + k, CYCNAME = '\u2190 ' + ({ essays: 'Essays', emails: 'Emails', articles: 'Articles', reviews: 'Reviews', story: 'Stories', reports: 'Reports' })[k];
    if (CYC && !window.__wfCycleTap) { window.__wfCycleTap = 1; window.addEventListener('click', function (e) {
      var a = e.target && e.target.closest && e.target.closest('#back, .back-link, a.back'); if (!a) return;
      var h = a.getAttribute('href') || '';
      if (/openModal=writing/.test(h) || h.indexOf(MODEL[k]) >= 0) { e.preventDefault(); e.stopImmediatePropagation(); (window.top || window).location.href = CYCURL; } }, true); }
    var P = new URLSearchParams(location.search);
    if (/\/challenge\/challenge\.html$/.test(location.pathname) && P.get('section') !== 'writing') return true;
    var here = hereOf();
    var pills = [
      ['practise', 'Practise', MODEL[k]],   /* 25 Nov 2026 (the owner): the Model is the entry; the rest are options */
      ['basics', 'Learn', '/skills/writing/five.html?task=' + k],
      ['exercises', 'Drill', '/skills/writing/practice.html?task=' + k],
      ['game', 'Game', '/skills/challenge/challenge.html?board=1&section=writing&topic=writing-' + TOPIC[k]]
    ];
    var css = document.createElement('style');
    css.textContent =
      '.wf-foot{position:fixed;left:0;right:0;bottom:0;z-index:41;display:flex;justify-content:center;background:#F3F1ED;border-top:1px solid rgba(20,17,14,.1);padding:.55rem 12px calc(.55rem + env(safe-area-inset-bottom,0px))}' +
      '.wf-st{display:flex;gap:2px;padding:3px;border-radius:999px;background:rgba(20,17,14,.07)}' +
      '.wf-s{font:700 .6875rem/1 Geist,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#8A8378;text-decoration:none;padding:.6rem .85rem;border-radius:999px;white-space:nowrap;-webkit-tap-highlight-color:transparent}' +
      '.wf-s.on{background:#FAF8F5;color:#14110E;box-shadow:0 1px 2px rgba(20,17,14,.12)}' +
      '.wf-s:focus-visible{outline:2px solid #C2956E;outline-offset:2px}' +
      '@media(max-width:380px){.wf-s{padding:.6rem .6rem;letter-spacing:.05em}}' +
      /* 28 Nov 2026 (a pupil's-eye audit: Write it was cut off at the right edge, so the path seemed
         not to end with him writing): the five steps fit a phone's width */
      '.wr-stages .wf-s{padding:.6rem .5rem;letter-spacing:.04em}@media(max-width:400px){.wr-stages .wf-s{font-size:.625rem;padding:.6rem .42rem}}' +
      /* the step track (and any page's own bottom bar) stands just above the footer */
      '.wr-foot{bottom:var(--wf-h,58px)!important}' +
      'body.has-wf-foot{padding-bottom:calc(var(--wf-h,58px) + 76px)!important}' +
      /* 25 Nov 2026 (the owner, on an iPhone: Question lost its track behind the footer): the step
         track is docked INSIDE the footer, one fixed block, so the two rows can never come apart */
      '.wf-foot.wf-two{flex-direction:column;align-items:stretch;padding-top:0}' +
      '.wf-foot.wf-two>.wf-st{align-self:center}' +
      '.wf-foot>.wr-foot{position:static!important;bottom:auto!important;left:auto!important;right:auto!important;z-index:auto!important;' +
        'background:none!important;border:0!important;border-bottom:1px solid rgba(20,17,14,.1)!important;margin:0 -12px .55rem!important;padding:.55rem 12px!important}' +
      '.wf-own{display:flex;justify-content:center}.wf-own .wf-s{padding:.5rem .6rem;font-size:.625rem;letter-spacing:.05em}' +
      'body.has-wf-two{padding-bottom:calc(var(--wf-h,120px) + 12px)!important}' +
      '.wf-next::after{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:#C2956E;margin-left:.35em;vertical-align:middle}' +
      '@media print{.wf-foot{display:none!important}}';
    document.head.appendChild(css);
    var f = document.createElement('nav'); f.className = 'wf-foot'; f.setAttribute('aria-label', NAME[k] + ': practise and help');
    f.innerHTML = '<div class="wf-st">' + pills.map(function (p) {
      return '<a class="wf-s be2-nohit' + (p[0] === here ? ' on" aria-current="page' : '') + '" href="' + p[2] + '" target="_top">' + p[1] + '</a>';
    }).join('') + '</div>';
    /* 12 Dec 2026 (the owner, from his phone: "some pages have accidentally kept the footer pills Practise Learn Drill Game;
       remove the tabs"): the four pills are never drawn, in a ring or not (the ring and each page's own header tabs are the
       map); the bar stays only to carry a page's step track (Model · Question · Plan · Full answer · Write it) where it has one */
    f.innerHTML = ''; f.style.display = 'none';
    document.body.appendChild(f);
    var fit = function () { document.documentElement.style.setProperty('--wf-h', f.offsetHeight + 'px'); };
    /* Write it is the track's fifth step but has no writing-chrome: it gets the same track here,
       Write it lit, so both rows stand on every step of every task (25 Nov 2026, the owner) */
    var ownAt = CYC ? '' : /\/writing\/write\.html$/.test(location.pathname) ? 'write' : '';   /* the cycle: no track (the ring is the map) */
    if (ownAt && !document.querySelector('.wr-foot.wr-steps') && STEPS[k]) {
      /* in a cycle the track is the ring's words and order: Question, Plan, Models, Samples (the gallery), Write it */
      var steps = !CYC ? STEPS[k] : ['question', 'plan', 'model', 'sample', 'write'].map(function (s) {
        var x = STEPS[k].filter(function (y) { return y[0] === s; })[0]; return x && (s === 'sample' ? ['sample', '/skills/writing/samples.html?task=' + k] : s === 'write' ? ['write', '/skills/writing/write.html?task=' + k] : x); }).filter(Boolean);
      var nm = function (s) { return s === 'write' ? 'Write it' : s === 'sample' ? (CYC ? 'Samples' : 'Full answer') : s === 'model' ? (CYC ? 'Models' : 'Model') : s.charAt(0).toUpperCase() + s.slice(1); };
      var tk = document.createElement('div'); tk.className = 'wr-foot wr-steps wf-own';
      tk.innerHTML = '<div class="wr-row"><div class="wr-stages wf-st" role="group" aria-label="Stages">' + steps.map(function (x) {
        return x[0] === ownAt ? '<span class="wr-stage wf-s on" aria-current="step">' + nm(x[0]) + '</span>'
          : '<a class="wr-stage wf-s be2-nohit" href="' + x[1] + '" target="_top">' + nm(x[0]) + '</a>';   /* the fourth step is Full answer (27 Nov 2026) */
      }).join('') + '</div></div>';
      document.body.appendChild(tk);
    }
    var dock = function () {
      var tr = document.querySelector('.wr-foot.wr-steps');
      if (!tr || tr.parentNode === f) return;
      f.insertBefore(tr, f.firstChild); f.classList.add('wf-two'); { f.style.display = ''; f.style.paddingBottom = 'calc(.1rem + env(safe-area-inset-bottom,0px))'; tr.style.setProperty('border-bottom', '0', 'important'); document.body.classList.add('has-wf-foot'); } document.body.classList.add('has-wf-two'); fit();
      try { window.dispatchEvent(new Event('wf-foot')); } catch (e) {}
    };
    /* WRITE IT WAITS (29 Nov 2026, two experts' walk-through: four steps of reading come before the one
       that asks him to write, and a pupil short of time reads them and never writes). The Model stays the
       entry. From his second visit to a task, until he has opened Write it for it, Write it on the track
       wears the caramel dot Reading uses for a text that waits: the step waiting for him. */
    var WK = 'be2.wtrack.v1', W = {};
    try { W = JSON.parse(localStorage.getItem(WK) || '{}') || {}; } catch (e) { W = {}; }
    var me = W[k] || {}, writing = /\/writing\/write\.html$/.test(location.pathname), waits = !!me.seen && !me.wrote && !writing;
    if (writing) me.wrote = 1; me.seen = 1; W[k] = me;
    try { localStorage.setItem(WK, JSON.stringify(W)); } catch (e) {}
    var light = function () {
      if (!waits) return;
      [].forEach.call(document.querySelectorAll('.wr-steps .wf-s, .wr-stages .wr-stage'), function (a) {
        if (/write it\s*$/i.test(a.textContent) && !a.classList.contains('wf-next')) { a.classList.add('wf-next'); a.setAttribute('aria-label', 'Write it, waiting for you'); }
      });
    };
    var dock0 = dock; dock = function () { dock0(); light(); };
    dock();
    if (window.MutationObserver) new MutationObserver(dock).observe(document.body, { childList: true, subtree: true });
    if (window.ResizeObserver) new ResizeObserver(fit).observe(f);
    fit(); window.addEventListener('resize', fit);
    try { window.dispatchEvent(new Event('wf-foot')); } catch (e) {}   /* writing-chrome.js re-measures the room it keeps */
    /* Write it is the track's last step: its back goes to the question, never to the old gate */
    if (/\/writing\/write\.html$/.test(location.pathname)) {
      var bl = document.getElementById('back') || document.querySelector('.back-link');
      if (bl) { bl.href = MODEL[k]; bl.textContent = '← ' + NAME[k]; }
    }
    if (CYC) { var cb = document.getElementById('back') || document.querySelector('.back-link');
      if (cb && (/openModal=writing/.test(cb.getAttribute('href') || '') || (cb.getAttribute('href') || '').indexOf(MODEL[k]) >= 0)) { cb.href = CYCURL; cb.textContent = CYCNAME; } }
    return true;
  }
  function go() { var n = 0; (function t() { if (!draw() && ++n < 30) setTimeout(t, 100); })(); }
  if (document.readyState !== 'loading') go(); else document.addEventListener('DOMContentLoaded', go);
})();

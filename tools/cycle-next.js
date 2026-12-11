/* THE RING'S NEXT STOP (1 Dec 2026, the owner: "fix them", after a pupil's-eye walk of the Writing cycle:
   stops 01–06 ended with nowhere to go but back, and a 15-year-old alone asked "what now?").
   On a page opened from a task's cycle, one quiet pill at the bottom left, Help's twin, names the ring's
   next stop ("Next stop · 03 Useful expressions ›": "stop", so it is never taken for a page's own Next, as Exercises' next line) and opens it, noting the visit as the ring does
   (intuity.cycle.<task>). The ring itself stays as it is: no Next on it. Nothing on 07 Write (the last stop),
   nothing outside a cycle, nothing in a frame. The stops come from the ring (cycle.html writes them to
   sessionStorage 'intuity.cycle.stops' when it opens), so the two never disagree.
   Like Help: it sits just above the page's bottom bars, tucks away while he scrolls down through a text,
   and steps aside while a results card or other dialog is open, or in a round's focus mode. */
(function () {
  'use strict';
  /* 8 Dec 2026 (the owner, on 5 sentences: "a pill that is replicating and goes up the screen"): a page that loads this twice
     (its own tag and writing-chrome.js) draws one pill, never two climbing over each other */
  if (window.__cycleNext) return; window.__cycleNext = 1;
  if (window.top !== window) return;
  var task, stops, P = new URLSearchParams(location.search);
  /* 2 Dec 2026: Speaking's ring (skills/speaking/cycle.html?part=N) uses the same pill. Its stops share pages
     (Listen and Speak are one page, Learn and Plan another), so a stop is matched by its page and its ?do= ?mode= ?view= */
  var SPK = /^\/skills\/speaking\//.test(location.pathname);
  try {
    if (SPK) {
      var sp = sessionStorage.getItem('intuity.scycle');
      stops = JSON.parse(sessionStorage.getItem('intuity.scycle.stops') || 'null');
      if (!sp || !stops || String(stops.part) !== sp || P.get('part') !== sp) return;
      task = 'speaking-p' + sp;
    } else {
      if (localStorage.getItem('intuity.cycle') === '0') return;
      task = sessionStorage.getItem('intuity.cycle.task');
      stops = JSON.parse(sessionStorage.getItem('intuity.cycle.stops') || 'null');
      if (!task || !stops || stops.task !== task) return;
    }
  } catch (e) { return; }
  if (!stops.list) return;

  if (!SPK) {
    /* the page must be this task's: its ?task=, ?type= or the board's topic, when it names one */
    var TOPIC = { essay: 'essays', email: 'emails', article: 'articles', review: 'reviews', story: 'story', report: 'reports' };
    var mine = P.get('task') || P.get('type') || '';
    var tm = /^writing-(\w+)/.exec(P.get('topic') || ''); if (!mine && tm) mine = TOPIC[tm[1]] || '';
    if (mine === 'narrative') mine = 'story';
    if (mine && ['essays', 'emails', 'articles', 'reviews', 'story', 'reports'].indexOf(mine) < 0) mine = '';   /* ?type=fa,op… names card sets (Study cards), not a task */
    if (mine && mine !== task) return;
  }

  /* a page that is a tab of a stop counts as that stop (8 Dec 2026, six stops): the Models tabs are 02 Models, the Exercises tabs 04 Exercises */
  /* 10 Dec 2026: 01 Samples and 02 Models are stops of their own again (Models is build.html; Study cards, off its tabs, still counts as 02) */
  var ALIAS = { '/skills/writing/cue-cards-print.html': '/skills/writing/build.html',
    '/skills/writing/five.html': '/skills/writing/build.html',   /* 11 Dec 2026: 5 sentences is a tab of 02 Models */
    '/skills/writing/expressions-gapfill.html': '/skills/writing/practice.html',
    '/skills/speaking/sort.html': '/skills/speaking/five.html' };   /* 8 Dec 2026: Speaking's Sort it is a tab of 03 Exercises */
  /* 8 Dec 2026: the stop opens the Model page with ?view=phrases; the path is what is matched */
  var here = -1;
  stops.list.forEach(function (s, i) {
    if (here >= 0) return;
    try { var u = new URL(s[1], location.origin); if (u.pathname !== (ALIAS[location.pathname] || location.pathname)) return;
      if (SPK && ['do', 'mode', 'view'].some(function (k) { return (u.searchParams.get(k) || '') !== (P.get(k) || (k === 'view' && /useful-expressions/.test(u.pathname) ? 'list' : '')); })) return;
      here = i; } catch (e) {}
  });
  if (here < 0 || here >= stops.list.length - 1) return;
  var nx = here + 1, next = stops.list[nx];

  function start() {
    var css = document.createElement('style');
    css.textContent =
      '.cn-pill{position:fixed;left:12px;bottom:12px;z-index:998;display:inline-flex;align-items:center;gap:.45em;max-width:calc(100vw - 120px);' +
        'font:600 .8125rem/1 Geist,system-ui,sans-serif;color:#14110E;background:#FAF8F5;text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;' +
        'border-radius:999px;padding:.6rem .85rem;box-shadow:0 2px 10px rgba(20,17,14,.14),0 0 0 1px rgba(20,17,14,.05);' +
        '-webkit-tap-highlight-color:transparent;transition:bottom .2s,opacity .2s,transform .2s}' +
      '.cn-pill i{font:600 .625rem/1 "Geist Mono",ui-monospace,monospace;font-style:normal;letter-spacing:.14em;text-transform:uppercase;color:#8A8378}' +
      '.cn-pill b{font-weight:700;color:#5E7A70}' +
      '.cn-pill.cn-tuck,.cn-pill.cn-cover{opacity:0;transform:translateY(14px);pointer-events:none}' +
      '.cn-pill:focus-visible{outline:2px solid #C2956E;outline-offset:2px}' +
      'body.playing .cn-pill{display:none!important}' +
      '@media print{.cn-pill{display:none!important}}';
    document.head.appendChild(css);
    var a = document.createElement('a');
    a.className = 'cn-pill'; a.href = next[1]; a.target = '_top';
    a.setAttribute('aria-label', 'Next stop: ' + (nx + 1) + ' ' + next[0]);
    a.innerHTML = '<i>Next stop</i><b></b><span></span><span aria-hidden="true">›</span>';
    a.querySelector('b').textContent = ('0' + (nx + 1)).slice(-2);
    a.querySelector('span').textContent = next[0];
    a.addEventListener('click', function () {
      var SK = 'intuity.cycle.' + task, st;
      try { st = JSON.parse(localStorage.getItem(SK)) || {}; } catch (e) { st = {}; }
      var done = st.done || [], at = st.at || {}; if (done.indexOf(nx) < 0) done.push(nx); at[nx] = Date.now();   /* the ring's tick lasts a week from here (1 Dec 2026) */
      try { localStorage.setItem(SK, JSON.stringify(SPK ? { cur: nx, done: done, at: at } : { cur: nx, done: done, at: at, v: 7 })); } catch (e) {}
    });
    document.body.appendChild(a);
    /* a page that scrolls gets room at its end, so its last button (Exercises' Check) can always come clear of the pill */
    var roomed = false;
    function room() {
      if (roomed || document.documentElement.scrollHeight <= window.innerHeight + 2) return;
      roomed = true;
      var pb = parseFloat(getComputedStyle(document.body).paddingBottom) || 0;
      document.body.style.setProperty('padding-bottom', (pb + 56) + 'px', 'important');
    }

    function place() {
      var vh = window.innerHeight, top = vh;
      [].forEach.call(document.body.querySelectorAll('body *'), function (el) {
        if (el === a || el.closest('.hp-ov') || el.classList.contains('hp-pill')) return;
        var cs = getComputedStyle(el);
        if (cs.position !== 'fixed' && cs.position !== 'sticky') return;
        if (cs.display === 'none' || cs.visibility === 'hidden') return;
        var r = el.getBoundingClientRect();
        if (r.width < 160 || r.height < 20 || r.height > vh * 0.45) return;
        if (r.top > vh * 0.5 && r.bottom > vh * 0.6 && r.top < top) top = r.top;
      });
      a.style.bottom = Math.max(12, vh - top + 10) + 'px';
      var dlg = [].some.call(document.querySelectorAll('[role=dialog],[aria-modal=true]'), function (d) {
        if (d.closest('.hp-ov') || d.closest('.ri-veil')) return false;
        var cs = getComputedStyle(d); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.1) return false;
        var r = d.getBoundingClientRect(); return r.width > 200 && r.height > vh * 0.4;
      });
      a.style.display = dlg ? 'none' : '';
      /* 1 Dec 2026 (a pupil's-eye check: at rest it covered Exercises' Check, Watch's chips and the Models' ‹ arrow):
         the pill never sits on a button, link or field of the page. It lifts just above what it would cover, while it
         stays in the lowest third of the screen; past that it steps aside until the page moves clear of it (the room at
         the page's end does that). A whole-card or whole-video tap area does not count. */
      var vh2 = window.innerHeight, bottom = Math.max(12, vh - top + 10), hit = false;
      var over = function (b) {
        var bt = vh2 - b, pr = { left: 12, right: 12 + a.offsetWidth, bottom: bt, top: bt - a.offsetHeight }, hi = null;
        [].forEach.call(document.querySelectorAll('button,a,input,textarea,select,[role=button]'), function (el) {
          if (el === a || a.contains(el) || el.closest('.hp-pill,.hp-ov,.cn-pill') || el.offsetParent === null) return;
          var r = el.getBoundingClientRect(); if (!r.width || !r.height || r.width * r.height > vh2 * window.innerWidth * 0.2) return;
          if (!(r.right <= pr.left || r.left >= pr.right || r.bottom <= pr.top || r.top >= pr.bottom)) hi = hi === null ? r.top : Math.min(hi, r.top);
        });
        return hi;
      };
      for (var k = 0; k < 4; k++) {
        var t = over(bottom); if (t === null) { hit = false; break; }
        hit = true; bottom = vh2 - t + 8;
        if (bottom + a.offsetHeight > vh2 / 3) break;
      }
      if (hit && over(bottom) === null && bottom + a.offsetHeight <= vh2 / 3) hit = false;
      /* lifted, it must not sit on the page's words either (Exercises' "Tap the phrase in order"): else it steps aside */
      /* 2 Dec 2026: on Speaking's stops the dialogue scrolls under its resting place (Listen covered Maya's task),
         so there the words rule holds at rest too; it comes back at the page's end, where room() leaves space */
      if (!hit && (SPK || bottom > Math.max(12, vh - top + 10))) {
        var bt2 = vh2 - bottom, R = { left: 12, right: 12 + a.offsetWidth, bottom: bt2, top: bt2 - a.offsetHeight };
        var tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null), nd, rg = document.createRange();
        while ((nd = tw.nextNode())) {
          if (!nd.nodeValue.trim() || !nd.parentElement || nd.parentElement.closest('.cn-pill,.hp-pill,.hp-ov') || nd.parentElement.offsetParent === null) continue;
          rg.selectNodeContents(nd); var rr = rg.getBoundingClientRect();
          if (rr.width && !(rr.right <= R.left || rr.left >= R.right || rr.bottom <= R.top || rr.top >= R.bottom)) { hit = true; break; }
        }
      }
      a.style.bottom = bottom + 'px';
      a.classList.toggle('cn-cover', hit);
    }
    place(); room(); window.addEventListener('resize', place);
    var lastY = window.scrollY;
    window.addEventListener('scroll', function () {
      var y = window.scrollY, d = y - lastY, end = y < 40 || window.innerHeight + y >= document.documentElement.scrollHeight - 40;
      if (end || d < -6) a.classList.remove('cn-tuck'); else if (d > 6) a.classList.add('cn-tuck');
      if (Math.abs(d) > 6 || end) lastY = y;
      place();
    }, { passive: true });
    setInterval(function () { place(); room(); }, 800);
    document.addEventListener('click', function () { setTimeout(place, 350); }, true);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

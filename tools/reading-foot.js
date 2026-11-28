/* INTUITY · READING FOOTER (28 Nov 2026, after a pupil's-eye audit: "Use of English has Learn ·
   Drill · Game behind every Part; Reading has nothing behind the texts").
   The same four slots as every other menu:
     Practise  the Part as in the paper: where the ring lands
     Learn     the Part's method, card by card, on real chunks of text
     Drill     one chunk and one question on one screen: find the place, then answer
     Game      the same skill against the clock
   Learn, Drill and Game live on one page, skills/reading/reading-lab.html?part=N&mode=…
   Nothing here switches to another Part. On the Part's own page the Text | Questions + Submit
   bar and the pinned strip stand just above this footer.
   Include on a page:  <script src="/tools/reading-foot.js?v=1" defer></script> */
(function () {
  'use strict';
  var PARTS = {
    5: '/skills/reading/multiple-choice-menu/reading-part5.html',
    6: '/skills/reading/gapped-texts-menu/reading-part6.html',
    7: '/skills/reading/multiple-matching-menu/reading-part7.html'
  };
  var LAB = '/skills/reading/reading-lab.html';
  var P = new URLSearchParams(location.search), path = location.pathname;

  function partOf() {
    for (var n in PARTS) if (path === PARTS[n]) return +n;
    if (path === LAB) return +P.get('part') || 5;
    return 0;
  }
  function draw() {
    var n = partOf(); if (!n) return true;
    if (!document.body || document.querySelector('.ef-foot')) return !!document.body;
    if (path === PARTS[n] && P.get('skill')) { /* the old skill drill on the Part page still counts as Drill */ }
    var here = path === LAB ? (P.get('mode') || 'drill') : (P.get('skill') ? 'drill' : 'practise');
    var pills = [['practise', 'Practise', PARTS[n]], ['learn', 'Learn', LAB + '?part=' + n + '&mode=learn'],
                 ['drill', 'Drill', LAB + '?part=' + n + '&mode=drill'], ['game', 'Game', LAB + '?part=' + n + '&mode=game']];
    var css = document.createElement('style');
    css.textContent =
      '.ef-foot{position:fixed;left:0;right:0;bottom:0;z-index:45;display:flex;flex-direction:column;align-items:stretch;background:#F3F1ED;border-top:1px solid rgba(20,17,14,.1);padding:.55rem 12px calc(.55rem + env(safe-area-inset-bottom,0px))}' +
      '.ef-st{align-self:center;display:flex;gap:2px;padding:3px;border-radius:999px;background:rgba(20,17,14,.07)}' +
      '.ef-s{font:700 .6875rem/1 Geist,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#8A8378;text-decoration:none;padding:.6rem .85rem;border-radius:999px;white-space:nowrap;-webkit-tap-highlight-color:transparent}' +
      '.ef-s.on{background:#FAF8F5;color:#14110E;box-shadow:0 1px 2px rgba(20,17,14,.12)}' +
      '.ef-s:focus-visible{outline:2px solid #C2956E;outline-offset:2px}' +
      '@media(max-width:380px){.ef-s{padding:.6rem .6rem;letter-spacing:.05em}}' +
      /* the Part page's own bar and pinned strip stand on the footer */
      'html body #bar.bar{bottom:var(--ef-h,58px)!important}' +
      'html body .viewrow{bottom:calc(var(--rd-bar-h,64px) + var(--ef-h,58px))!important}' +
      'html body .ri-pill:not(.ri-in){bottom:calc(var(--rd-bar-h,64px) + var(--rd-pin-h,0px) + var(--ef-h,58px) + 10px)!important}' +
      'body.has-ef-foot{padding-bottom:calc(var(--rd-bar-h,0px) + var(--rd-pin-h,0px) + var(--ef-h,58px) + 18px)!important}' +
      '@media print{.ef-foot{display:none!important}}';
    document.head.appendChild(css);
    var f = document.createElement('nav'); f.className = 'ef-foot'; f.setAttribute('aria-label', 'Reading Part ' + n + ': practise, learn, drill, game');
    f.innerHTML = '<div class="ef-st">' + pills.map(function (p) {
      return '<a class="ef-s be2-nohit' + (p[0] === here ? ' on" aria-current="page' : '') + '" href="' + p[2] + '" target="_top">' + p[1] + '</a>';
    }).join('') + '</div>';
    document.body.appendChild(f); document.body.classList.add('has-ef-foot');
    var fit = function () { document.documentElement.style.setProperty('--ef-h', f.offsetHeight + 'px'); };
    if (window.ResizeObserver) new ResizeObserver(fit).observe(f);
    fit();
    return true;
  }
  if (!draw()) document.addEventListener('DOMContentLoaded', draw);
})();

/* INTUITY · THE STUDY CARD (7 Dec 2026): see tools/study-card.css. On a phone the card keeps its printed
   shape and is zoomed to the screen's width (as the Study cards are); SCARD.fit(root) steps a long card's
   type down until it fits.  Include: <link rel="stylesheet" href="/tools/study-card.css?v=1">
   <script src="/tools/study-card.js?v=1"></script> */
(function () {
  'use strict';
  function zoom() { var w = Math.min(window.innerWidth - 24, 397); document.documentElement.style.setProperty('--scz', (w / 397).toFixed(3)); }
  zoom(); window.addEventListener('resize', zoom);
  function fit(root) {
    [].forEach.call((root || document).querySelectorAll('.scard'), function (c) {
      c.classList.remove('sm', 'xs', 'xxs');
      ['sm', 'xs', 'xxs'].some(function (k) { if (c.scrollHeight <= c.clientHeight + 1) return true; c.classList.add(k); return false; });
    });
  }
  window.SCARD = { fit: fit, zoom: zoom };
})();

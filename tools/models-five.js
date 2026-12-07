/* INTUITY · 5 SENTENCES | MODELS (7 Dec 2026, the owner: "the model mode and 5 sentences could be merged into one
   page… either it opens in 5 sentences by default or models… research the psychology and decide").
   03 Models is one tab now, with the app's Play | List toggle under the tabs: 5 SENTENCES | MODELS.
   It opens on 5 sentences: one whole short text on one topic, filled in, five slots (concrete before abstract,
   one complete worked example before thirteen frames with gaps; a first view a pupil can take in at once).
   Once he has chosen Models, his choice stands for that task (an expert needs the variety, not the skeleton).
   The two views are still two files (five.html, build.html?view=models&embed=1); a tap swaps them in place
   (location.replace), so back still leads out of 03 Models, never to the other view.
   Inside a frame (Write it's Models card) nothing changes and no toggle is drawn.
   Include in <head> of both pages:  <script src="/tools/models-five.js?v=1"></script> */
(function () {
  'use strict';
  try { if (window.top !== window) return; } catch (e) { return; }
  var P = new URLSearchParams(location.search), FIVE = /\/writing\/five\.html$/.test(location.pathname);
  var OK = { essays: 1, emails: 1, articles: 1, reviews: 1, reports: 1, story: 1 };
  var task = FIVE ? P.get('task') : P.get('type');
  if (!OK[task]) { if (FIVE) return; try { task = sessionStorage.getItem('intuity.gen.type'); } catch (e) {} }
  if (!OK[task]) return;
  if (!FIVE && P.get('embed') !== '1') return;   /* Build your own is its own tab */
  var KEY = 'intuity.models.view.' + task;
  function pref() { try { return localStorage.getItem(KEY) || 'five'; } catch (e) { return 'five'; } }
  function urlOf(v) { return v === 'five' ? '/skills/writing/five.html?task=' + task : '/skills/writing/build.html?type=' + task + '&view=models&embed=1'; }
  /* the Models gallery opens on 5 sentences until he has chosen Models */
  if (!FIVE && pref() !== 'models') { location.replace(urlOf('five')); return; }
  var tries = 0;
  function draw() {
    if (document.getElementById('mfTog')) return;
    /* under the roof's tabs (tools/writing-roof.js draws them a moment after load) */
    var nav = document.querySelector('nav.roof'), stage = document.getElementById('stage');
    if (!nav && ++tries < 30) { setTimeout(draw, 100); return; }
    if (!nav && !stage) return;
    var st = document.createElement('style');
    st.textContent = '.mf-row{display:flex;justify-content:center;margin:2px 0 8px}' +
      '.mf-tog{display:inline-flex;background:rgba(118,118,128,.12);border-radius:999px;padding:3px}' +
      '.mf-tog button{all:unset;cursor:pointer;border-radius:999px;padding:8px 14px;font:700 10.5px/1 Geist,system-ui,sans-serif;letter-spacing:.11em;text-transform:uppercase;color:#4A4541;-webkit-tap-highlight-color:transparent}' +
      '.mf-tog button.on{background:#FFFFFF;color:#14110E}' +
      '.mf-tog button:focus-visible{outline:2px solid #C2956E;outline-offset:2px}';
    document.head.appendChild(st);
    var row = document.createElement('div'); row.className = 'mf-row'; row.id = 'mfTog';
    var now = FIVE ? 'five' : 'models';
    row.innerHTML = '<div class="mf-tog" role="group" aria-label="How to see the models">' +
      [['five', '5 sentences'], ['models', 'Models']].map(function (x) {
        return '<button type="button" data-v="' + x[0] + '"' + (x[0] === now ? ' class="on" aria-pressed="true"' : ' aria-pressed="false"') + '>' + x[1] + '</button>'; }).join('') + '</div>';
    if (nav) nav.parentNode.insertBefore(row, nav.nextSibling); else stage.parentNode.insertBefore(row, stage);
    [].forEach.call(row.querySelectorAll('button'), function (b) {
      b.onclick = function () { var v = b.dataset.v; if (v === now) return;
        try { localStorage.setItem(KEY, v); } catch (e) {}
        location.replace(urlOf(v)); };
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', draw); else draw();
})();

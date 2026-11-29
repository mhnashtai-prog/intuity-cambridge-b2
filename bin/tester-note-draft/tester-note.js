/* tester-note.js · 29 Nov 2026
   THE TESTERS' NOTE PILL. From 30 Nov 2026 to the sale on 5 Jan 2027 the owner's pupils test the app.
   Opening /testers.html once turns tester mode on for that phone (localStorage be2.tester). Then a small
   "Note" pill sits bottom left, opposite Help, on every page. One tap opens a card that already knows the
   page: a reaction (Confusing · Broken · Boring · Love it · Idea) and a line if they like. It is sent to the
   Netlify form "tester" (its static twin is in index.html), anonymous, like Tell us; offline, it waits on the
   phone and goes next time. After 5 Jan 2027 tester mode ends by itself, so buyers never see the pill.
   Loaded by tools/be2-brand.js. */
(function () {
  if (window.TesterNote) return;
  var END = new Date('2027-01-05T00:00:00Z').getTime(), KEY = 'be2.tester', QUEUE = 'be2.tester.queue', SENT = 'be2.tester.sent';
  var on = false;
  try { on = localStorage.getItem(KEY) === '1' && Date.now() < END; } catch (e) {}
  if (!on || window.top !== window || /\/testers\.html$/.test(location.pathname)) return;
  window.TesterNote = true;

  var REACT = [['confusing', 'Confusing'], ['broken', 'Broken'], ['boring', 'Boring'], ['love', 'Love it'], ['idea', 'Idea']];

  var css =
    '.tn-pill{position:fixed;left:12px;bottom:88px;z-index:999;font:600 .8125rem/1 Geist,system-ui,sans-serif;color:#FAF8F5;background:#8E6238;' +
      'border:0;border-radius:999px;padding:.6rem .95rem;box-shadow:0 2px 10px rgba(20,17,14,.18);cursor:pointer;-webkit-tap-highlight-color:transparent;transition:bottom .2s}' +
    '.tn-pill:focus-visible{outline:2px solid #14110E;outline-offset:2px}' +
    '.tn-ov{position:fixed;inset:0;z-index:1000;background:rgba(20,17,14,.32);display:flex;align-items:flex-end;justify-content:center}' +
    '.tn-ov[hidden]{display:none}' +
    '.tn-sheet{width:min(560px,100%);max-height:86vh;overflow:auto;background:#F3F1ED;border-radius:18px 18px 0 0;color:#14110E;' +
      'padding:1.1rem 1rem calc(1rem + env(safe-area-inset-bottom));box-shadow:0 -8px 30px rgba(20,17,14,.2);font-family:Geist,system-ui,sans-serif}' +
    '.tn-k{font:600 .625rem/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:#8E6238;margin:0 0 .35rem}' +
    '.tn-h{font:700 1.05rem/1.25 Geist,system-ui,sans-serif;margin:0 0 .2rem}' +
    '.tn-p{font-size:.8125rem;line-height:1.4;color:#4A4541;margin:0 0 .8rem}' +
    '.tn-r{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 .8rem}' +
    '.tn-r button{all:unset;cursor:pointer;min-height:40px;padding:0 .9rem;display:inline-flex;align-items:center;border-radius:999px;' +
      'background:rgba(118,118,128,.12);font:600 .8125rem/1 Geist,system-ui,sans-serif;color:#4A4541}' +
    '.tn-r button[aria-pressed="true"]{background:#14110E;color:#FAF8F5}' +
    '.tn-t{width:100%;box-sizing:border-box;min-height:84px;border:1px solid rgba(20,17,14,.14);border-radius:12px;padding:.7rem;font:400 16px/1.4 Geist,system-ui,sans-serif;background:#FAF8F5;color:#14110E;resize:vertical}' +
    '.tn-row{display:flex;justify-content:space-between;align-items:center;gap:8px;margin:.8rem 0 0}' +
    '.tn-x{all:unset;cursor:pointer;font:650 14px/1 Geist,system-ui,sans-serif;color:#8E6238;padding:12px 4px}' +
    '.tn-go{all:unset;box-sizing:border-box;cursor:pointer;min-height:44px;padding:0 22px;display:inline-flex;align-items:center;border-radius:999px;background:#14110E;color:#FAF8F5;font:700 14px/1 Geist,system-ui,sans-serif}' +
    '.tn-go[aria-disabled="true"]{opacity:.35;cursor:default}' +
    '.tn-done{font-size:.9375rem;line-height:1.5;margin:.4rem 0 .2rem}' +
    '@media(min-width:700px){.tn-ov{align-items:center}.tn-sheet{border-radius:18px}}' +
    '@media print{.tn-pill{display:none}}';

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function where() {
    return (document.title || '').replace(/\s+/g, ' ').trim().slice(0, 80);
  }

  /* sending, as Tell us does: a Netlify form post; on failure the note waits on the phone */
  function post(r) {
    var body = new URLSearchParams(Object.assign({ 'form-name': 'tester', bot: '' }, r)).toString();
    return fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: body })
      .then(function (res) { if (!res.ok) throw new Error(res.status); });
  }
  function q() { try { return JSON.parse(localStorage.getItem(QUEUE) || '[]'); } catch (e) { return []; } }
  function setQ(a) { try { localStorage.setItem(QUEUE, JSON.stringify(a.slice(-30))); } catch (e) {} }
  function flush() { var a = q(); if (!a.length || !navigator.onLine) return; post(a[0]).then(function () { setQ(q().slice(1)); flush(); }, function () {}); }
  function send(r) {
    try { localStorage.setItem(SENT, String((+localStorage.getItem(SENT) || 0) + 1)); } catch (e) {}
    return post(r).catch(function () { var a = q(); a.push(r); setQ(a); });
  }

  function start() {
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var pill = document.createElement('button'); pill.type = 'button'; pill.className = 'tn-pill'; pill.textContent = 'Note';
    pill.setAttribute('aria-haspopup', 'dialog'); pill.setAttribute('aria-label', 'Tester note about this page');
    var ov = document.createElement('div'); ov.className = 'tn-ov'; ov.hidden = true;
    ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true'); ov.setAttribute('aria-label', 'Tester note');
    document.body.appendChild(pill); document.body.appendChild(ov);

    var pick = '';
    function open() {
      pick = '';
      ov.innerHTML = '<div class="tn-sheet"><p class="tn-k">Tester note</p><p class="tn-h">' + esc(where() || 'This page') + '</p>' +
        '<p class="tn-p">What is it like here? No name is sent.</p>' +
        '<div class="tn-r" role="group" aria-label="Reaction">' + REACT.map(function (r) {
          return '<button type="button" data-r="' + r[0] + '" aria-pressed="false">' + r[1] + '</button>'; }).join('') + '</div>' +
        '<textarea class="tn-t" maxlength="600" placeholder="Say what happened, or what you would change (optional)"></textarea>' +
        '<div class="tn-row"><button type="button" class="tn-x">Not now</button><button type="button" class="tn-go" aria-disabled="true">Send</button></div></div>';
      ov.hidden = false;
      var go = ov.querySelector('.tn-go'), t = ov.querySelector('.tn-t');
      function ready() { go.setAttribute('aria-disabled', pick || t.value.trim() ? 'false' : 'true'); }
      ov.querySelectorAll('.tn-r button').forEach(function (b) {
        b.onclick = function () {
          pick = pick === b.dataset.r ? '' : b.dataset.r;
          ov.querySelectorAll('.tn-r button').forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.r === pick ? 'true' : 'false'); });
          ready();
        };
      });
      t.oninput = ready;
      go.onclick = function () {
        if (go.getAttribute('aria-disabled') === 'true') return;
        send({ page: location.pathname + location.search, title: where(), reaction: pick, note: t.value.trim().slice(0, 600),
               when: new Date().toISOString(), device: (navigator.userAgent || '').slice(0, 160) + ' · ' + innerWidth + '×' + innerHeight });
        ov.querySelector('.tn-sheet').innerHTML = '<p class="tn-k">Tester note</p><p class="tn-done">Thank you. It’s on its way.</p>' +
          '<div class="tn-row"><span></span><button type="button" class="tn-go">Done</button></div>';
        ov.querySelector('.tn-go').onclick = close;
      };
      ov.querySelector('.tn-x').onclick = close;
      (ov.querySelector('.tn-r button') || go).focus();
    }
    function close() { ov.hidden = true; pill.focus(); }
    pill.onclick = open;
    ov.addEventListener('click', function (e) { if (e.target === ov) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !ov.hidden) close(); });

    /* stand at the same height as Help (which sits above the page's bars), and step aside for a dialog */
    function place() {
      var hp = document.querySelector('.hp-pill');
      if (hp && hp.style.bottom) pill.style.bottom = hp.style.bottom;
      var dlg = document.querySelector('[role="dialog"]:not(.tn-ov):not([hidden])');
      var busy = dlg && dlg.offsetParent !== null;
      pill.style.display = busy ? 'none' : '';
    }
    place(); setInterval(place, 700);
    flush(); window.addEventListener('online', flush);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

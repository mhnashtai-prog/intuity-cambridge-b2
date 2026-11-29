/* ═══════════════════════════════════════════════════════════════════════
   INTUITY · KEEP YOUR PROGRESS (29 Nov 2026)

   Everything a pupil has done lives in this browser only (no accounts, no
   server). A new phone, a cleared browser or a school laptop would start
   him from nothing: his Daily 5 deck, his bests, his board. So Your board
   ends on one quiet line:

       New phone?  Save my progress · Restore

   Save   puts every INTUITY key of this browser into one small file
          (intuity-progress-2026-11-29.json). On a phone it opens the share
          sheet, so it can go to Files, Drive or a chat with himself.
   Restore reads such a file back on the other phone. It adds and replaces
          the keys in the file and leaves any others alone, then reloads.

   Nothing leaves the phone unless the pupil sends the file himself.
   Include on a page:  <script src="/tools/progress-keep.js?v=1"></script>
   Then:               ProgressKeep.mount(element)   (appends the line)
   ═══════════════════════════════════════════════════════════════════════ */
(function (g) {
  'use strict';
  var SKIP = /^(__probe__)$/;

  function stamp() { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }

  function collect() {
    var keys = {};
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var k = localStorage.key(i); if (!k || SKIP.test(k)) continue;
        keys[k] = localStorage.getItem(k);
      }
    } catch (e) {}
    return { app: 'INTUITY', kind: 'progress', version: 1, saved: new Date().toISOString(), keys: keys };
  }

  function say(box, text) { var p = box.querySelector('.pk-say'); if (p) { p.textContent = text; p.hidden = !text; } }

  function save(box) {
    var data = collect(), n = Object.keys(data.keys).length;
    if (!n) { say(box, 'Nothing to save yet: answer something first.'); return; }
    var name = 'intuity-progress-' + stamp() + '.json';
    var blob = new Blob([JSON.stringify(data)], { type: 'application/json' });
    var file = null;
    try { file = new File([blob], name, { type: 'application/json' }); } catch (e) {}
    /* a phone: the share sheet (Files, Drive, a chat with yourself); otherwise a download */
    if (file && navigator.canShare && navigator.canShare({ files: [file] }) && navigator.share) {
      navigator.share({ files: [file], title: 'My INTUITY progress' })
        .then(function () { say(box, 'Saved. On the other phone: Your board › Restore.'); })
        .catch(function (e) { if (e && e.name !== 'AbortError') download(blob, name, box); });
      return;
    }
    download(blob, name, box);
  }

  function download(blob, name, box) {
    var url = URL.createObjectURL(blob), a = document.createElement('a');
    a.href = url; a.download = name; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 1500);
    say(box, 'Saved as ' + name + '. On the other phone: Your board › Restore.');
  }

  function restore(box, file) {
    var r = new FileReader();
    r.onload = function () {
      var data; try { data = JSON.parse(r.result); } catch (e) { data = null; }
      if (!data || data.app !== 'INTUITY' || !data.keys || typeof data.keys !== 'object') {
        say(box, 'That file is not an INTUITY progress file.'); return; }
      var ks = Object.keys(data.keys);
      var when = '';
      try { var dd = new Date(data.saved); if (!isNaN(dd)) when = dd.getDate() + ' ' + ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][dd.getMonth()]; } catch (e) {}
      /* ask once, on the page (no browser dialog): the file replaces what this phone has for the same pages */
      var ask = box.querySelector('.pk-ask');
      ask.innerHTML = 'Bring back the progress saved' + (when ? ' on ' + when : '') + '? It replaces this phone’s progress for the same pages. ' +
        '<button type="button" class="pk-yes">Yes, restore</button> <button type="button" class="pk-no">Not now</button>';
      ask.hidden = false; say(box, '');
      ask.querySelector('.pk-no').onclick = function () { ask.hidden = true; };
      ask.querySelector('.pk-yes').onclick = function () {
        var put = 0;
        ks.forEach(function (k) { if (SKIP.test(k)) return; try { localStorage.setItem(k, String(data.keys[k])); put++; } catch (e) {} });
        ask.hidden = true;
        say(box, put ? 'Restored. Opening your board…' : 'Nothing could be restored on this phone.');
        if (put) setTimeout(function () { location.reload(); }, 900);
      };
    };
    r.readAsText(file);
  }

  function mount(host) {
    if (!host || host.querySelector('.pk')) return;
    if (!document.getElementById('pk-css')) {
      var st = document.createElement('style'); st.id = 'pk-css';
      st.textContent =
        '.pk{margin:28px 0 8px;padding-top:14px;border-top:1px solid rgba(20,17,14,.1);text-align:center;font:400 .8rem/1.5 Geist,system-ui,sans-serif;color:#4A4541}' +
        '.pk button{all:unset;cursor:pointer;color:#8E6238;font-weight:600;padding:10px 4px;-webkit-tap-highlight-color:transparent}' +
        '.pk button:focus-visible{outline:2px solid #C2956E;outline-offset:2px;border-radius:6px}' +
        '.pk-say,.pk-ask{margin:.4rem auto 0;max-width:28rem}' +
        '.pk-ask .pk-yes{background:#14110E;color:#FAF8F5;border-radius:999px;padding:8px 16px;margin:6px 4px 0}' +
        '.pk-ask .pk-no{color:#4A4541;margin:6px 4px 0}';
      document.head.appendChild(st);
    }
    var box = document.createElement('div'); box.className = 'pk';
    box.innerHTML = 'New phone? <button type="button" class="pk-save">Save my progress</button> · ' +
      '<button type="button" class="pk-load">Restore</button>' +
      '<input type="file" accept=".json,application/json" hidden>' +
      '<p class="pk-say" hidden></p><p class="pk-ask" hidden></p>';
    host.appendChild(box);
    var inp = box.querySelector('input');
    box.querySelector('.pk-save').onclick = function () { save(box); };
    box.querySelector('.pk-load').onclick = function () { inp.value = ''; inp.click(); };
    inp.onchange = function () { if (inp.files && inp.files[0]) restore(box, inp.files[0]); };
  }

  g.ProgressKeep = { mount: mount, collect: collect };
})(window);

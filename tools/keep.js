/* KEEP · save, clear, open, delete (11 Dec 2026, the owner: "when kids accidentally left the page, they lost their
   texts and some found them and continued… the page needs to be a bit like Microsoft email tool: clear, delete, save,
   retrieve; the same with tests in Use of English and Reading, because the point is to give them options").

   One quiet bar a page shows under its work: "Saved 12:04" (the page saves as he goes; the bar says so), then three
   low pills: Save (saves now and says so), Clear (empties the page, with Undo for a few seconds) and the list
   ("My drafts · 3"), a signature card with everything this page has kept on the phone, newest first, each with
   Open › and Delete (asked once, on its own row: "Delete it? Yes, delete · Keep it"). The page keeps its own storage;
   it hands the bar five functions:
     Keep.bar(host, { list:'My drafts', noun:'draft',
       at()      -> when the work in hand was last saved (ms) or 0,
       has()     -> is there anything in hand to save or clear,
       save()    -> save now,
       clear()   -> empty the work in hand; returns a function that undoes it,
       items()   -> [{id, title, sub, at, here}]  (here: the one on screen),
       open(id), del(id) })
   Leave clear out where the page has its own Clear (its footer's); the bar then shows none. It returns { paint() }: call it after the page saves, so the time stays true. Nothing leaves the phone. */
(function () {
  if (window.Keep) return;
  var CSS = '.kp{display:flex;align-items:center;gap:5px;flex-wrap:nowrap;margin:.55rem 0 .2rem;font:600 .58rem/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.07em;text-transform:uppercase}' +
    '.kp .kp-s{flex:1;min-width:0;color:#6B655E;display:flex;align-items:center;gap:5px;white-space:nowrap;overflow:hidden}' +
    '.kp .kp-s i{width:6px;height:6px;border-radius:50%;background:#7C9A8A;flex:none}.kp .kp-s.no i{background:#C9C2B8}' +
    '.kp button{font:inherit;letter-spacing:inherit;text-transform:inherit;color:#3A3633;background:rgba(118,118,128,.12);border:0;border-radius:999px;padding:7px 9px;min-height:30px;cursor:pointer;white-space:nowrap;flex:none}' +
    '.kp button:disabled{opacity:.4;cursor:default}.kp button.flash{background:#7C9A8A;color:#fff}' +
    '.kp-toast{position:fixed;left:50%;bottom:88px;transform:translateX(-50%);z-index:9999;background:#2B2724;color:#FBF8F3;border-radius:999px;padding:9px 10px 9px 16px;font:500 .85rem/1.2 Geist,system-ui,sans-serif;display:flex;gap:12px;align-items:center;box-shadow:0 6px 24px rgba(0,0,0,.18)}' +
    '.kp-toast button{background:#FBF8F3;color:#2B2724;border:0;border-radius:999px;padding:6px 12px;font:600 .62rem/1 "Geist Mono",monospace;letter-spacing:.1em;text-transform:uppercase;cursor:pointer}' +
    '.kp-scrim{position:fixed;inset:0;z-index:9998;background:rgba(244,241,236,.94);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);display:flex;align-items:center;justify-content:center;padding:16px}' +
    '.kp-card{background:#FBF8F3;width:92vw;max-width:560px;max-height:84vh;overflow:auto;padding:24px 22px 18px;box-shadow:0 0 0 1px rgba(0,0,0,.04),0 18px 50px rgba(120,90,60,.18)}' +
    '.kp-k{display:flex;align-items:center;gap:8px;font:600 .62rem/1 "Geist Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:#8E6238}' +
    '.kp-k:before{content:"";width:18px;height:3px;background:#B0865C}.kp-k span{flex:1}' +
    '.kp-x{background:none;border:0;font-size:1.25rem;line-height:1;color:#3A3633;cursor:pointer;padding:4px 6px}' +
    '.kp-t{font-family:Anton,Impact,sans-serif;font-size:1.6rem;line-height:1.05;margin:.7rem 0 .2rem;text-transform:uppercase;color:#1F1C1A}' +
    '.kp-h{font:400 .85rem/1.45 Geist,system-ui,sans-serif;color:#6B655E;margin:0 0 .6rem}' +
    '.kp-row{border-top:1px solid rgba(0,0,0,.09);padding:.75rem 0;display:flex;gap:10px;align-items:center}' +
    '.kp-row .kp-m{flex:1;min-width:0;font:400 .9rem/1.35 Geist,system-ui,sans-serif;color:#1F1C1A}' +
    '.kp-row .kp-m b{display:block;font-weight:600;overflow:hidden;text-overflow:ellipsis;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}' +
    '.kp-row .kp-m small{display:block;color:#6B655E;font-size:.78rem;margin-top:2px}' +
    '.kp-row .kp-m em{font-style:normal;color:#4F6E63;font-weight:600}' +
    '.kp-row button{font:600 .6rem/1 "Geist Mono",monospace;letter-spacing:.1em;text-transform:uppercase;border:0;border-radius:999px;padding:8px 11px;cursor:pointer;background:rgba(118,118,128,.12);color:#3A3633;white-space:nowrap}' +
    '.kp-row button.kp-o{background:#2B2724;color:#FBF8F3}.kp-row button.kp-y{background:#A8553A;color:#fff}' +
    '.kp-row .kp-q{flex:1;font:500 .88rem/1.3 Geist,system-ui,sans-serif;color:#1F1C1A}' +
    '.kp-none{border-top:1px solid rgba(0,0,0,.09);padding:1rem 0 .4rem;font:400 .9rem/1.45 Geist,system-ui,sans-serif;color:#6B655E}';
  var st = document.createElement('style'); st.textContent = CSS; (document.head || document.documentElement).appendChild(st);

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function when(t) {
    if (!t) return '';
    var d = new Date(t), now = new Date(), hm = String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0');
    if (d.toDateString() === now.toDateString()) return hm;
    var y = new Date(now); y.setDate(now.getDate() - 1);
    if (d.toDateString() === y.toDateString()) return 'yesterday ' + hm;
    return d.getDate() + ' ' + ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][d.getMonth()] + ' ' + hm;
  }
  function toast(msg, undo) {
    document.querySelectorAll('.kp-toast').forEach(function (x) { x.remove(); });
    var t = document.createElement('div'); t.className = 'kp-toast'; t.setAttribute('role', 'status');
    t.innerHTML = '<span>' + esc(msg) + '</span>' + (undo ? '<button type="button">Undo</button>' : '');
    document.body.appendChild(t);
    var gone = setTimeout(function () { t.remove(); }, undo ? 8000 : 2200);
    if (undo) t.querySelector('button').onclick = function () { clearTimeout(gone); t.remove(); undo(); };
  }

  function list(o, after) {
    var sc = document.createElement('div'); sc.className = 'kp-scrim'; sc.setAttribute('role', 'dialog'); sc.setAttribute('aria-modal', 'true');
    var card = document.createElement('div'); card.className = 'kp-card'; sc.appendChild(card);
    function shut() { sc.remove(); document.removeEventListener('keydown', key); }
    function key(e) { if (e.key === 'Escape') shut(); }
    var down = false;
    sc.addEventListener('pointerdown', function (e) { down = e.target === sc; });
    sc.addEventListener('click', function (e) { if (e.target === sc && down) shut(); });
    document.addEventListener('keydown', key);
    function paint() {
      var it = (o.items() || []).slice().sort(function (a, b) { return (b.at || 0) - (a.at || 0); });
      card.innerHTML = '<div class="kp-k"><span>Saved on this phone</span><button type="button" class="kp-x" aria-label="Close">✕</button></div>' +
        '<p class="kp-t">' + esc(o.list) + '</p><p class="kp-h">' + esc(o.hint || 'Open one to carry on. Delete one you no longer need.') + '</p>' +
        (it.length ? it.map(function (x) {
          return '<div class="kp-row" data-id="' + esc(x.id) + '"><div class="kp-m"><b>' + esc(x.title) + '</b><small>' + (x.here ? '<em>Open now</em> · ' : '') + esc(x.sub || '') + (x.at ? ' · ' + when(x.at) : '') + '</small></div>' +
            (x.here ? '' : '<button type="button" class="kp-o">Open ›</button>') + '<button type="button" class="kp-d">Delete</button></div>';
        }).join('') : '<p class="kp-none">Nothing saved yet. Your ' + esc(o.noun || 'work') + 's are kept here as you go.</p>');
      card.querySelector('.kp-x').onclick = shut;
      card.querySelectorAll('.kp-row').forEach(function (r) {
        var id = r.dataset.id, ob = r.querySelector('.kp-o');
        if (ob) ob.onclick = function () { shut(); o.open(id); };
        r.querySelector('.kp-d').onclick = function () {
          var keep = r.innerHTML;
          r.innerHTML = '<span class="kp-q">Delete it? It can’t come back.</span><button type="button" class="kp-y">Yes, delete</button><button type="button" class="kp-n">Keep it</button>';
          r.querySelector('.kp-n').onclick = paint;
          r.querySelector('.kp-y').onclick = function () { o.del(id); paint(); if (after) after(); toast('Deleted'); };
        };
      });
    }
    paint(); document.body.appendChild(sc);
    var x = card.querySelector('.kp-x'); if (x) x.focus({ preventScroll: true });
  }

  function bar(host, o) {
    if (!host) return { paint: function () {} };
    var el = document.createElement('div'); el.className = 'kp'; el.setAttribute('aria-label', 'Save, clear or open what you have kept');
    host.appendChild(el);
    function paint() {
      var at = o.at && o.at(), has = o.has ? o.has() : true, n = (o.items() || []).length;
      el.innerHTML = '<span class="kp-s' + (at ? '' : ' no') + '"><i></i>' + (at ? 'Saved ' + when(at) : 'Saves as you go') + '</span>' +
        '<button type="button" class="kp-save"' + (has ? '' : ' disabled') + '>Save</button>' +
        (o.clear ? '<button type="button" class="kp-clear"' + (has ? '' : ' disabled') + '>Clear</button>' : '') +
        '<button type="button" class="kp-list">' + esc(o.list) + (n ? ' · ' + n : '') + '</button>';
      el.querySelector('.kp-save').onclick = function () {
        o.save(); paint(); var b = el.querySelector('.kp-save'); b.classList.add('flash'); b.textContent = 'Saved ✓';
        setTimeout(function () { b.classList.remove('flash'); b.textContent = 'Save'; }, 1400);
      };
      if (o.clear) el.querySelector('.kp-clear').onclick = function () {
        var undo = o.clear(); paint();
        toast('Cleared', undo ? function () { undo(); paint(); } : null);
      };
      el.querySelector('.kp-list').onclick = function () { list(o, paint); };
    }
    paint();
    return { paint: paint, el: el };
  }
  /* drafts(prefix): one page's kept answers, by its own id (a set, a text): save(id, data), load(id), drop(id),
     all() -> [{id, d}], last() -> the id worked on last. save() writes only when the answers changed, so a set merely
     opened keeps its old time. */
  function drafts(pre) {
    function get(k) { try { return JSON.parse(localStorage.getItem(pre + k) || 'null'); } catch (e) { return null; } }
    return {
      save: function (id, a) {
        var old = get(id), js = JSON.stringify(a);
        if (old && JSON.stringify(old.a) === js) return old.at;
        try { localStorage.setItem(pre + id, JSON.stringify({ a: a, at: Date.now() })); localStorage.setItem(pre + 'last', String(id)); } catch (e) {}
        return Date.now();
      },
      load: function (id) { var d = get(id); return d && d.a ? d : null; },
      drop: function (id) { try { localStorage.removeItem(pre + id); if (localStorage.getItem(pre + 'last') === String(id)) localStorage.removeItem(pre + 'last'); } catch (e) {} },
      all: function () { var out = []; try { for (var n = 0; n < localStorage.length; n++) { var k = localStorage.key(n); if (k.indexOf(pre) || k === pre + 'last') continue; var d = get(k.slice(pre.length)); if (d && d.a) out.push({ id: k.slice(pre.length), d: d }); } } catch (e) {} return out; },
      last: function () { try { return localStorage.getItem(pre + 'last'); } catch (e) { return null; } }
    };
  }
  window.Keep = { bar: bar, list: list, when: when, toast: toast, drafts: drafts };
})();

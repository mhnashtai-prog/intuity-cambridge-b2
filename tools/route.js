/* THE ROUTE (30 Nov 2026 – 5 Jan 2027, beside the pupils' survey)
   The owner, 30 Nov 2026: "a map of where they went first, what they found useful most and what
   they found confusing can help us to trace the route". Each page a pupil opens (and each menu on
   the home page) is noted on his phone, in order, with the time: only the page, nothing he typed.
   /route.html shows the route, lets him mark a stop Useful or Confusing, and sends it, anonymously,
   with the survey's answers (netlify/functions/trial.js). Nothing is noted after 5 Jan 2027.
   Loaded by tools/be2-brand.js, and directly on Speaking's test page. */
(function () {
  if (window.IntuityRoute) return;
  var KEY = 'intuity.route.v1', MAX = 200, END = Date.parse('2027-01-06T00:00:00Z');
  var KEEP = ['task', 'section', 'topic', 'type', 'part', 'paper', 'mode', 'set', 'verb'];
  function rd() { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } }
  function wr(a) { try { localStorage.setItem(KEY, JSON.stringify(a.slice(-MAX))); } catch (e) {} }
  function key() {
    var u; try { u = new URL(location.href); } catch (e) { return location.pathname; }
    var q = []; KEEP.forEach(function (k) { var v = u.searchParams.get(k); if (v) q.push(k + '=' + v); });
    return u.pathname.replace(/\/index\.html$/, '/') + (q.length ? '?' + q.join('&') : '');
  }
  function name() {
    if (/^\/(index\.html)?$/.test(location.pathname)) return 'Home';
    var t = (document.title || '').replace(/^INTUITY\s*[—–-]\s*/, '').trim();
    return t && t !== 'INTUITY' ? t : location.pathname.split('/').pop().replace(/\.html$/, '');
  }
  function add(k, n) {
    if (Date.now() > END) return;
    var a = rd(), last = a[a.length - 1], t = Date.now();
    if (last && last[1] === k && t - last[0] < 5 * 60e3) return;   /* a reload is not a new stop */
    a.push([t, String(k).slice(0, 90), String(n || '').slice(0, 60)]); wr(a);
  }
  function here() {
    if (window.top !== window) return;                              /* a framed page belongs to its host */
    if (/\/(trial|route)\.html$/.test(location.pathname)) return;
    add(key(), name());
  }
  window.IntuityRoute = { add: add, read: rd };
  here();
  window.addEventListener('pageshow', function (e) { if (e.persisted) here(); });
})();

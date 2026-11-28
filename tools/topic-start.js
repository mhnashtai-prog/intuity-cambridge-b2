/* INTUITY · TOPIC PAGES START PLAYING (11 Nov 2026, from the likability audit)
   Loaded at the end of each grammar topic page (tenses-rules.html and its nine
   siblings), after the page's own script, whose functions it uses by name.
   1 · Every visit opens on Practice (28 Nov 2026; until then the first visit
       opened on Learn). The Rules are one tap away in the header.
   2 · (28 Nov 2026) Removed: Gap-fill and Rewrite wait on the pendulum until the
       pupil picks a set (the owner's rule: they always pick a set first).
   A ?mode= in the address still wins: a teacher's link or a game's way back. */
(function () {
  var KEY = 'intuity.topic.' + location.pathname, P = new URLSearchParams(location.search);
  function get(k) { try { return localStorage.getItem(KEY + k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(KEY + k, String(v)); } catch (e) {} }

  /* 2 · (removed 28 Nov 2026, the owner: the pendulum showed for a moment, then a set appeared by
     itself.) The pupil always picks the set: the gate is a decision, and it waits for it. */

  /* 1 · (28 Nov 2026, a pupil's-eye audit: a first visit landed on the present simple card and read as
     "is this app for beginners?") every visit opens on Practice, the first one too: the pendulum asks
     for a set, and the Rules are one tap away, or one Why? away after a Not yet */
  set('.seen', 1);
  if (!P.get('mode') && document.querySelector('.mode-btn[data-mode="quiz"]') && typeof window.switchMode === 'function') {
    try { if (typeof window.mountFrames === 'function') window.mountFrames(); window.switchMode('quiz'); } catch (e) {}
    /* the header's Learn / Practise / Play switch follows the mode now open */
    setTimeout(function () { var row = document.querySelector('.mode-selector'); if (!row) return;
      row.__mgShown = null; row.classList.add('mg-sync'); row.classList.remove('mg-sync'); }, 250);
  }
})();

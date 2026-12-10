/* ═══════════════════════════════════════════════════════════════════════
   SPEAKING · THE PART'S FOOTER (24 Nov 2026)
   The owner: when I open Structures, the footer with the four options should
   stay as it is, so I can go back. One footer for the four pages of a Part,
   Writing's pill row, the page you are on lit:
     Practise    skills/speaking/test.html?part=N
     Structures  skills/speaking/five.html?part=N
     Drills      Maya's drill for the Part (mirror.html for Part 1)
     Games       skills/speaking/useful-expressions.html?part=N&view=play
   The Part comes from ?part=N (mirror.html is Part 1). Without a Part the page
   is not inside a Part, and no footer is drawn.
   ═══════════════════════════════════════════════════════════════════════ */
(function(){
  'use strict';
  /* 4 Dec 2026 (audit: the ring said "Covered 100%" after seven taps, before a page had loaded): a stop where he does
     something is done once he has done it, not when it is opened. A page calls spDid(part, stop) at that moment (stop
     0 Listen, 1 Learn, 3 Game, 4 Sort it, 5 Rehearse: codes, not the ring's numbers since its six stops of 8 Dec 2026; 06 Speak counts its own SPOKEN), and the ring
     (skills/speaking/cycle.html) reads 'intuity.scycle.did.pN'. Like a visit, it lasts a week. */
  window.spDid = function (pn, stop) { try { var k = 'intuity.scycle.did.p' + pn, o = JSON.parse(localStorage.getItem(k) || '{}');
    o[stop] = Date.now(); localStorage.setItem(k, JSON.stringify(o)); } catch (e) {} };
  var P = new URLSearchParams(location.search), path = location.pathname;
  var part = Math.max(0, Math.min(4, +(P.get('part') || 0) || 0)) || (/\/mirror\.html$/.test(path) ? 1 : 0);
  if (!part) return;
  var here = /\/test\.html$/.test(path) ? 'practise' : /\/five\.html$/.test(path) ? 'structures'
    : /\/(drills|mirror|sort)\.html$/.test(path) ? 'drills' : /\/useful-expressions\.html$/.test(path) ? 'games' : '';
  if (!here) return;
  /* 2 Dec 2026: THE SPEAKING RING (skills/speaking/cycle.html?part=N). Opened from a Part's ring, a page draws no
     footer (the ring is the only map, as in Writing's), its back link leads to the ring, and the Next stop pill
     (tools/cycle-next.js) names the ring's next stop. The ring's flag is the tab's (sessionStorage 'intuity.scycle');
     the Speaking menu clears it. */
  var ring = ''; try { ring = sessionStorage.getItem('intuity.scycle') || ''; } catch (e) {}
  /* 4 Dec 2026 (the owner, on the old Part 2 page with Practise | Learn | Drill | Game: "what page is this?"): there is no
     Speaking outside the ring. A Part's page opened without the ring's flag (the menu reopened, a restored tab, an old link)
     joins its ring: the flag is set, the back link leads to the ring, and no old footer is drawn. */
  if (+ring !== part) { ring = String(part); try { sessionStorage.setItem('intuity.scycle', ring); } catch (e) {} }
  if (ring && +ring === part) {
    var RING = '/skills/speaking/cycle.html?part=' + part;
    /* 3 Dec 2026 (the owner: "is there a pill that is a distraction, too early, not relevant, too noisy, in the wrong
       order or on the wrong page? can the pills be redistributed fairly?"): one stop, one job. Inside a ring the
       pills that open another stop of the same ring go, the ring and Next stop are the way there:
       01 Listen shows Listen only (Speak's record dot came too early), 07 Speak shows Speak only (the model comes
       back when his turn ends); Learn and Plan lose their Step by step | My answer toggle, Useful expressions and
       Game their Play | List toggle (each is its own stop); Plan loses "Practise Part N now", which is 07 Speak. */
    var DO = (new URLSearchParams(location.search).get('do') || '');
    document.documentElement.classList.add('sring'); if (DO) document.documentElement.setAttribute('data-do', DO);
    var css = document.createElement('style');
    css.textContent = '.sp-roof{display:flex;justify-content:center;gap:.25rem;margin:-.25rem 0 .35rem;white-space:nowrap}' +
      '.sp-roof a{color:#4A4541;display:inline-block;padding:.45rem .7rem;font:700 .6875rem/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;-webkit-tap-highlight-color:transparent}' +
      '.sp-roof a.on{color:#14110E;background:rgba(118,118,128,.12);border-radius:999px}' +
      'html.sring .wr-foot,html.sring .wr-stages,html.sring .stage-row,html.sring .onward{display:none!important}' +
      'html.sring[data-do=listen] #spk,html.sring[data-do=speak] #lis{display:none!important}';
    document.head.appendChild(css);
    /* 4 Dec 2026 (the owner: "it says Part 2, but there is a back arrow that says Part 2… should the subtitle tell the
       user the page they are visiting?"): the back link names the Part, the subtitle names the stop, in the ring's words */
    var Q = new URLSearchParams(location.search), VIEW = Q.get('view') || 'list', MODE = Q.get('mode') || '';
    /* 8 Dec 2026: six stops, as Writing's; Learn and Sort it are the two tabs of 03 Exercises */
    var STOP = here === 'practise' ? (DO === 'speak' ? '06 Speak' : '01 Listen')
      : here === 'structures' ? (MODE === 'mine' ? '05 Rehearse' : '03 Exercises')
      : here === 'games' ? (VIEW === 'play' ? '04 Game' : '02 Useful expressions')
      : /\/sort\.html$/.test(path) ? '03 Exercises' : '';
    /* 03 Exercises' two tabs, Learn · Sort it, under the title line, as Writing's Exercises roof */
    var EX = (here === 'structures' && MODE !== 'mine') || /\/sort\.html$/.test(path);
    var tabs = function () { if (!EX || document.querySelector('nav.sp-roof')) return; var top = document.querySelector('.header-top'); if (!top) return;
      var n = document.createElement('nav'); n.className = 'sp-roof roof'; n.setAttribute('aria-label', 'Exercises');
      var on = /\/sort\.html$/.test(path) ? 1 : 0;
      n.innerHTML = [['Learn', '/skills/speaking/five.html?part=' + part], ['Sort it', '/skills/speaking/sort.html?part=' + part]].map(function (t, i) {
        return '<a href="' + t[1] + '"' + (i === on ? ' class="on" aria-current="page"' : '') + '>' + t[0] + '</a>'; }).join('');
      top.parentNode.insertBefore(n, top.nextSibling); };
    var title = function () { var t = document.querySelector('.app-subtitle'), want = 'Speaking \u00b7 ' + STOP; if (!t || !STOP) return;
      if (t.textContent !== want) t.textContent = want;
      /* a page that writes its own subtitle later (after its data loads) is put back to the stop's name */
      if (!t.__stopWatch && window.MutationObserver) { t.__stopWatch = 1; new MutationObserver(function () { if (t.textContent !== want) t.textContent = want; }).observe(t, { childList: true, characterData: true, subtree: true }); } };
    var back = function () { title(); tabs();
      [].forEach.call(document.querySelectorAll('a.back-link,#back,a.back'), function (a) {
        if (a.tagName !== 'A') { a.onclick = function (e) { e.preventDefault(); location.href = RING; }; return; }
        a.href = RING; a.target = '_top'; a.textContent = '\u2190 Part ' + part;
      });
    };
    var nx = document.createElement('script'); nx.src = '/tools/cycle-next.js?v=101210'; nx.defer = true;
    var go = function () { back(); setTimeout(back, 400); document.body.appendChild(nx); };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
    return;
  }
  /* 25 Nov 2026: the drill for every Part is Mirroring, built from Tomás's and Beatriz's turns */
  var DRILL = '/skills/speaking/sort.html?part=' + part;   /* 3 Dec 2026: Sort it replaced Mirror */
  var ITEMS = [['practise','Practise','/skills/speaking/test.html?part=' + part],
               ['structures','Learn','/skills/speaking/five.html?part=' + part],
               ['drills','Drill',DRILL],
               ['games','Game','/skills/speaking/useful-expressions.html?part=' + part + '&view=play']];
  var css = document.createElement('style');
  css.textContent =
    '.sp-foot{position:fixed;left:0;right:0;bottom:0;z-index:210;display:flex;justify-content:center;background:var(--screen,#F3F1ED);border-top:1px solid rgba(20,17,14,.12);padding:.6rem 1rem calc(.6rem + env(safe-area-inset-bottom))}' +
    '.sp-foot .sp-st{display:flex;gap:.1rem;background:rgba(20,17,14,.06);border-radius:999px;padding:.2rem}' +
    '.sp-foot .sp-s{font:700 .6875rem/1 Geist,system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;padding:.55rem .8rem;border-radius:999px;color:rgba(20,17,14,.5);text-decoration:none}' +
    '.sp-foot .sp-s.on{background:#FAF8F5;color:#14110E;box-shadow:0 1px 2px rgba(20,17,14,.10)}' +
    '.sp-foot .sp-s:focus-visible{outline:2px solid #C2956E;outline-offset:2px}' +
    '@media(max-width:380px){.sp-foot .sp-s{padding:.5rem .55rem;letter-spacing:.04em}}' +
    'body.has-sp-foot{padding-bottom:calc(3.6rem + env(safe-area-inset-bottom))}';
  document.head.appendChild(css);
  function draw(){
    if (document.querySelector('.sp-foot')) return;
    var nav = document.createElement('nav');
    nav.className = 'sp-foot'; nav.setAttribute('aria-label', 'Part ' + part);
    nav.innerHTML = '<div class="sp-st" role="group">' + ITEMS.map(function(it){
      return it[0] === here ? '<span class="sp-s on" aria-current="page">' + it[1] + '</span>'
                            : '<a class="sp-s" href="' + it[2] + '">' + it[1] + '</a>';
    }).join('') + '</div>';
    document.body.appendChild(nav); document.body.classList.add('has-sp-foot');
  }
  /* 3 Dec 2026 (the owner, on the List lit as GAME: "are the options in the footer phrase-related or do they cover
     other areas of speaking?"): the footer is the whole Part (Practise the dialogue, Learn its moves, Drill in
     Mirror, Game the phrases' game). Useful expressions' List is a reference, not the Game, so it lights no slot;
     the page tells the footer when its view changes (window.spFoot). */
  if (here === 'games' && (P.get('view') || 'play') !== 'play') here = '';
  window.spFoot = function (h) { here = h || ''; var n = document.querySelector('.sp-foot'); if (n) n.remove(); draw(); };
  if (document.body) draw(); else document.addEventListener('DOMContentLoaded', draw);
})();

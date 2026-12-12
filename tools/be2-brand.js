/* ═══════════════════════════════════════════════════════════════════════
   Be2FIRST — THE WORDMARK, IN ONE PLACE  ·  v1
   ═══════════════════════════════════════════════════════════════════════

   ONE LINE PER PAGE, in <head>, WITHOUT defer:

     <script src="/tools/be2-brand.js?v=20261212a"></script>

   Why <head>: the CSS below is injected before the first paint, so the old
   name is hidden from frame one and the mark appears in its place — no
   flash of "INTUITY", no jump.

   WHAT IT DOES
   1. Any registered brand slot (BRAND_SLOTS) whose text is exactly the old
      name becomes the Be2FIRST mark.
        .app-title       → the full stacked mark, replacing the element
                           (identical to the hand-built Past Modals header)
        everything else  → a compact inline mark sized to its host
   2. A slot with extra words ("INTUITY — Build Review") keeps its words;
      only the name is swapped, as plain text.
   3. The tab title is rewritten too.

   TO REBRAND AGAIN: change MARK_HTML / NEW_NAME below. Nothing else.

   WHAT IT DOES NOT TOUCH, deliberately:
     postMessage keys ({intuity:'tests'} etc.) — invisible to learners, and
     renaming them half-way would break the frames that talk to each other.
     File names (intuity-shell.css …) — same reason.
   ═══════════════════════════════════════════════════════════════════════ */
/* ONE LOOK ON EVERY PHONE (16 Nov 2026, pupils' Android phones in class): a phone set to large text
   enlarges words but not the layout, so headers wrapped into three lines and collided with the back
   link. Every page keeps its own text size, as the home page does. */
/* ONE TONE FOR THE MODE SELECTORS (26 Nov 2026, the owner: "the grey is too faint or too
   dark… it seems to be the same colour as the text; it should be slightly darker, not too
   much"). Unselected tabs were four greys across the app (#756B6E, #8A8378, #9A948B, and the
   body text's #5C5852). Now one: #4A4541, a step darker than the body text and well short of
   the selected tab's black, which keeps its pill. */
(function () { try { var st = document.createElement('style'); st.textContent =
  '.vtab:not(.active),.ttab:not(.active),.ftab:not(.active),.mode-btn:not(.active),.viewbtn:not(.active),' +
  '.parts a:not(.on),.roof a:not(.on),.mk-t:not(.on),.mg-b:not(.on),' +
  '.pl-switch button[aria-checked=false],.rd-pages button[aria-checked=false]{color:#4A4541!important}';
  (document.head || document.documentElement).appendChild(st); } catch (e) {} })();
/* OUTSIDE PHOTOS (29 Nov 2026): a blocked photo becomes a card that describes it (tools/photo-fallback.js) */
(function () { try { var sc = document.createElement('script'); sc.src = '/tools/photo-fallback.js?v=2'; (document.head || document.documentElement).appendChild(sc); } catch (e) {} })();
/* THE PENDULUM SAYS WHAT IT IS (30 Nov 2026, the owner in class: "many kids fail to click on the pendulum…
   should the word Start plus a click sign go inside the ring?"). On every pendulum that is a button:
   - "Start" in small capitals inside the ring, under its sign, as Daily 5's dial already says it;
   - the sign in the light caramel, not a dark one lost on the dark core;
   - the line under it ("Tap to play Storyboard", "Pick a set above…") answers a tap too, because that
     is where pupils tapped; it forwards to the pendulum, which does what it always did;
   - the swing holds still under a finger. */
(function () { try {
  var st = document.createElement('style');
  st.textContent =
    '.pend-hang[role=button]{cursor:pointer}' +
    '.pend-hang[role=button]:active,.pend-hang[role=button]:hover{animation-play-state:paused}' +
    '.pend-hang[role=button] .pend-dial>span:not(.pend-cue){color:#E9C98F!important}' +
    '.pend-hang[role=button] .pend-cue{position:absolute;left:0;right:0;bottom:24%;z-index:3;text-align:center;pointer-events:none;' +
      'font:600 9px/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.2em;text-transform:uppercase;color:#E9C98F;opacity:.85}' +
    '.pend-hang[role=button] .pend-dial>span:not(.pend-cue){transform:translateY(-4px)}' +
    '.pend-tap{cursor:pointer}';
  (document.head || document.documentElement).appendChild(st);
  function arm() {
    var ps = document.querySelectorAll('.pend-hang[role=button]');
    for (var i = 0; i < ps.length; i++) (function (p) {
      var d = p.querySelector('.pend-dial');
      if (d && !d.querySelector('.pend-cue') && !/start/i.test(d.textContent || '') && (p.offsetWidth || 96) >= 80) {
        var c = document.createElement('span'); c.className = 'pend-cue'; c.setAttribute('aria-hidden', 'true'); c.textContent = 'Start'; d.appendChild(c); }
      var s = p.nextElementSibling, n = 0;
      while (s && n < 2) {
        if (!s.hasAttribute('data-pend-tap') && !s.matches('a,button,input,select,textarea,[role=button]') &&
            !s.querySelector('a,button,input,select,textarea,[role=button],[role=tab]')) {
          s.setAttribute('data-pend-tap', '1'); s.classList.add('pend-tap');
          s.addEventListener('click', function () { p.click(); });
        }
        s = s.nextElementSibling; n++;
      }
    })(ps[i]);
  }
  var t = null, kick = function () { clearTimeout(t); t = setTimeout(arm, 120); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arm); else arm();
  try { new MutationObserver(kick).observe(document.documentElement, { childList: true, subtree: true }); } catch (e) {}
} catch (e) {} })();
/* ON THE HOME SCREEN (29 Nov 2026): every page names the app's manifest and icon, so "Add to Home
   Screen" from any page gives the INTUITY ring, not a screenshot of the page. The home page also has
   them in its own <head>; nothing is added twice. */
(function () { try { var h = document.head || document.documentElement;
  function add(rel, href, extra) { if (document.querySelector('link[rel="' + rel + '"]')) return;
    var l = document.createElement('link'); l.rel = rel; l.href = href; if (extra) for (var k in extra) l.setAttribute(k, extra[k]); h.appendChild(l); }
  add('manifest', '/manifest.webmanifest');
  add('apple-touch-icon', '/assets/app-icons/apple-touch-icon.png');
  add('icon', '/assets/app-icons/favicon-48.png', { type: 'image/png', sizes: '48x48' });
  if (!document.querySelector('meta[name="apple-mobile-web-app-title"]')) {
    var m = document.createElement('meta'); m.name = 'apple-mobile-web-app-title'; m.content = 'INTUITY'; h.appendChild(m); }
} catch (e) {} })();
/* THE RING'S NAME (4 Dec 2026): inside a Writing ring the subtitle names the page's stop ("Writing · 05 Exercises"; tools/ring-title.js) */
(function () { try { if (!/^\/skills\/(writing|challenge)\//.test(location.pathname) || !sessionStorage.getItem('intuity.cycle.task')) return;
  var s = document.createElement('script'); s.src = '/tools/ring-title.js?v=101211'; s.defer = true; (document.head || document.documentElement).appendChild(s); } catch (e) {} })();
/* THE ROUTE (30 Nov 2026 – 5 Jan 2027): each page opened is noted on the phone for /route.html (tools/route.js) */
/* THE CYCLE, ON TRIAL (1 Dec 2026): a page opened from a task's cycle (skills/writing/cycle.html) leads back
   to the cycle, not to the Writing menu; the menu forgets the cycle when it opens */
(function () { try {
  if (localStorage.getItem('intuity.cycle') === '0') return;
  var t = sessionStorage.getItem('intuity.cycle.task'); if (!t) return;
  var NAME = { essays: 'Essays', emails: 'Emails', articles: 'Articles', reviews: 'Reviews', story: 'Stories', reports: 'Reports' };
  var MODEL = { essays: /\/essays\/essay-model\.html/, emails: /\/emails\/email-model\.html/, articles: /\/articles\/article-model\.html/,
    reviews: /\/reviews\/reviews-cards\.html/, story: /\/narrative\/narrative-cards\.html/, reports: /\/reports\/reports-cards\.html/ };
  function home(h) { return /openModal=writing/.test(h) || /\/writing\/gate\.html/.test(h) || (MODEL[t] && MODEL[t].test(h)); }
  function fix() { [].forEach.call(document.querySelectorAll('#back, .back-link, a.back'), function (a) {
    var h = a.getAttribute('href') || '';
    if (home(h) && !(MODEL[t] && MODEL[t].test(location.pathname))) { a.href = '/skills/writing/cycle.html?task=' + t; a.textContent = '\u2190 ' + (NAME[t] || 'Back'); a.removeAttribute('onclick'); } });
    /* 1 Dec 2026 (the owner: "a kid will get lost"): the old gate is never a way out of a cycle (How to answer's ✕, Challenge 2's back) */
    [].forEach.call(document.querySelectorAll('a[href*="/writing/gate.html"]'), function (a) { a.href = '/skills/writing/cycle.html?task=' + t; if (/^\s*\u2190/.test(a.textContent)) a.textContent = '\u2190 ' + (NAME[t] || 'Back'); }); }
  if (document.readyState !== 'loading') fix(); else document.addEventListener('DOMContentLoaded', fix);
  addEventListener('load', function () { fix(); setTimeout(fix, 400); setTimeout(fix, 1500); });
  /* the task's own scripts (writing-roof.js, writing-chrome.js) may set their back link later: the tap decides */
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('#back, .back-link, a.back, a[href*="/writing/gate.html"]'); if (!a) return;
    var h = a.getAttribute('href') || '';
    if (home(h)) {
      e.preventDefault(); e.stopPropagation(); (window.top || window).location.href = '/skills/writing/cycle.html?task=' + t; }
  }, true);
} catch (e) {} })();
(function () { try { if (window.top !== window) return; var sc = document.createElement('script'); sc.src = '/tools/route.js?v=1'; (document.head || document.documentElement).appendChild(sc); } catch (e) {} })();
/* THE HELP PILL (27 Nov 2026): one pill, one corner, a FiveCard on tap; only where help is written (tools/help-pill.js) */
(function () { try { var sc = document.createElement('script'); sc.src = '/tools/help-pill.js?v=26'; sc.defer = true;
  (document.head || document.documentElement).appendChild(sc); } catch (e) {} })();
/* THE NEXT PILL (29 Nov 2026): one quiet pill at the end of something, offering another clever page on
   the same material, the kind of thinking named first (tools/next-pill.js) */
(function () { try { var sc = document.createElement('script'); sc.src = '/tools/next-pill.js?v=6'; sc.defer = true;
  (document.head || document.documentElement).appendChild(sc); } catch (e) {} })();

/* The subtitle sits centred under INTUITY, a little clear of the back link (27 Nov 2026: long topic
   names such as "Relative pronouns & more" ran flush against "← GRAMMAR") */
(function () { try { var st = document.createElement('style');
  st.textContent = 'html body .header-title .app-subtitle{text-align:center!important}html body .header-top .header-title{padding-left:8px;padding-right:8px}';
  (document.head || document.documentElement).appendChild(st); } catch (e) {} })();

/* GRAMMAR IS CRITICISM-FREE (27 Nov 2026, the owner; as Writing, Use of English and Reading): a miss is
   soft caramel and grey, never pink or red. Grammar's pages and its boards (challenge, boardgame without
   section=vocabulary) take Use of English's calm colours. */
(function () { try {
  var L = location;
  /* 27 Nov 2026: Vocabulary joins, so every page takes the calm miss colours */
  var st = document.createElement('style'); st.textContent =
    ':root,html body{--wrong:#9A6A3C!important;--wrong-soft:rgba(154,106,60,.1)!important;--wrong-rgb:154,106,60!important;' +
    '--tile-no-ink:#8C857B!important;--tile-no-bg:rgba(20,17,14,.05)!important}';
  (document.head || document.documentElement).appendChild(st); } catch (e) {} })();

/* THREE RULES FOR CHOOSING (27 Nov 2026, the owner: "beige highlights should be completely removed …
   toggle switches black and light grey, selector header tabs in grey"). The app had beige tracks,
   white knobs, black knobs and caramel underlines for the same jobs. Now:
     WHICH ONE (header rows: sets, tests, texts, topics, sections) — words, and the chosen one on the
       flat light grey iOS pill (the sliding pill of intuity-overflow.js, or a still one where a row
       has none). No underline.
     WHICH VIEW (a toggle: All | One at a time, Text | Questions, Cards | Phrases) — the Play | List
       pill: a light grey track, the chosen side black, small capitals.
     WHICH PAGE (the footers: Practise · Learn · Drill · Game) — untouched: the iOS white-on-grey.
   html body + !important, because many pages still carry their own tab CSS after this loads. */
(function () { try {
  var TOG = '.viewtog,.seg,.modes,.vmode,.view-toggle,.mode-toggle,.nav-pill,.mode-pill,.register-bar,.mk-tog,.mg,.fc-seg,.pr-seg,.wr-stages:not(.wf-st)';
  /* rows of their own making that choose WHICH ONE (topics, sets, families, activities): 27 Nov 2026 audit */
  var ROW = '.f5subs,.cat-nav-buttons,.set-row,.pl-fams,.affix-row,.pr-kind,.test-selector,.mixrow,.topic-tabs,.pr-tabs';
  var ON = '.active,.on,[aria-selected=true],[aria-pressed=true],[aria-checked=true],[aria-current=page],[aria-current=true]';
  var TAB = '.vtab,.ttab,.ftab,.mode-selector .mode-btn';
  var GREY = 'rgba(118,118,128,.12)';
  var st = document.createElement('style'); st.textContent =
  /* which view: the toggle */
  'html body :is(' + TOG + '){background:' + GREY + '!important;border:none!important;box-shadow:none!important;border-radius:999px!important;padding:3px!important}' +
  'html body :is(' + TOG + ') :is(button,a){background:none!important;border:none!important;box-shadow:none!important;border-radius:999px!important;color:#4A4541!important;' +
    "font:700 10.5px/1 'Geist',system-ui,sans-serif!important;letter-spacing:.11em!important;text-transform:uppercase!important;padding:8px 13px!important;min-height:0!important}" +
  /* 28 Nov 2026 (the owner: flat, "all the pages across the app"): the chosen side is white on the light track, never black */
  /* 28 Nov 2026: and when hovered. A phone keeps :hover on the last button tapped, and
     intuity-pills.css's "chosen + hover" rule (black) outranked this one: the side just chosen went black. */
  'html body :is(' + TOG + ') :is(button,a):is(' + ON + '),html body :is(' + TOG + ') :is(button,a):is(' + ON + '):hover{background:#FFFFFF!important;color:#14110E!important}' +
  'html body :is(' + TOG + ') :is(button,a) small{color:inherit!important;opacity:.6}' +
  /* the toggles that kept their own black (28 Nov 2026 sweep): the full test's Start | Instructions, Reading's
     Text | Questions, the Phrase bank's Play | List, the boards' Question | Noughts & Crosses, Writing practice's parts */
  'html body :is(.ft-sw,.rd-pages,.pl-switch,.gseg,.pr-seg):not(#x) :is(span,div){background-color:transparent}' +
  'html body :is(.ft-sw,.rd-pages,.pl-switch,.gseg,.pr-seg):not(#x) :is(button,a):not(.run):is(' + ON + '){background:#FFFFFF!important;color:#14110E!important;box-shadow:none!important}' +
  'html body :is(.seg .thumb,.mode-toggle-slider,.toggle-thumb){background:#FFFFFF!important;box-shadow:none!important}' +
  /* which page: a row of pages inside a footer keeps the footers' iOS white-on-grey, not the toggle (27 Nov 2026) */
  'html body .foot :is(.nav-pill) :is(button,a){font:700 .6875rem/1 Geist,system-ui,sans-serif!important;letter-spacing:.08em!important}' +
  'html body .foot :is(.nav-pill) :is(button,a):is(' + ON + '){background:#FAF8F5!important;color:#14110E!important;box-shadow:0 1px 2px rgba(20,17,14,.12)!important}' +
  /* which one: Prefixes | Suffixes chooses a set, in the header */
  'html body #kind.seg{background:none!important;padding:0!important}' +
  'html body #kind.seg :is(button,a):is(' + ON + '){background:' + GREY + '!important;color:#14110E!important}' +
  /* which one: the set row above the tests is a header row, not a toggle */
  'html body .set-choice .seg{background:none!important;padding:0!important}' +
  'html body .set-choice .seg :is(button,a){color:#4A4541!important}' +
  'html body .set-choice .seg :is(button,a):is(' + ON + '){background:' + GREY + '!important;color:#14110E!important}' +
  /* which one: header tabs, grey and never underlined */
  'html body :is(' + TAB + '):is(.active,[aria-current=page],[aria-current=true])::after{content:none!important;display:none!important}' +
  'html body :is(' + TAB + '):is(.active,[aria-current=page],[aria-current=true]){background:' + GREY + '!important;color:#14110E!important;border-radius:999px!important;box-shadow:none!important;border-bottom:none!important;text-decoration:none!important}' +
  'html body .ovf-row.has-pill > :is(' + TAB + ',button,a){background:none!important}' +
  /* the Master pages' test row is a header row too: no outlines, the chosen test on the grey pill */
  'html body .mk-trow .mk-t{border-color:transparent!important;background:none!important;color:#4A4541!important}' +
  'html body .mk-trow .mk-t.done{color:#14110E!important}' +
  'html body .mk-trow .mk-t.on{background:' + GREY + '!important;color:#14110E!important}' +
  'html body :is(' + ROW + '){background:none!important;box-shadow:none!important;border-color:transparent!important}' +
  'html body :is(' + ROW + ') > :is(button,a){background:none!important;border-color:transparent!important;box-shadow:none!important;color:#4A4541!important}' +
  'html body :is(' + ROW + ') > :is(button,a)::after{content:none!important}' +
  'html body :is(' + ROW + ') > :is(button,a):is(' + ON + '){background:' + GREY + '!important;color:#14110E!important;border-radius:999px!important}' +
  /* the last caramel underlines (27 Nov 2026 audit): rows that marked the chosen one with a line */
  'html body :is(.mode-btn.active,.tabitem.active,.kind button[aria-checked=true],.tabs a[aria-current=page]){box-shadow:none!important;border-bottom-color:transparent!important;background:' + GREY + '!important;color:#14110E!important;border-radius:999px!important}' +
  /* FLAT (28 Nov 2026, the owner: "make the highlighted pills in the header more flat and less intense",
     after the Claude app's own pills): the Rules · Practise · Play switch is one light track, no second
     ring, the chosen side white; the header's chosen pills sit lower and lighter, and keep a 44px
     touch area through the invisible hit pseudo-element */
  'html body .mg.mg.mg{background:none!important;padding:0!important}' +
  'html body .mg.mg .mg-in.mg-in{background:' + GREY + '!important;padding:3px!important;box-shadow:none!important}' +
  'html body .mg.mg .mg-in .mg-b.mg-b{box-shadow:none!important;color:#4A4541!important;min-height:0!important;padding:.42rem .95rem!important}' +
  'html body .mg.mg .mg-in .mg-b.mg-b.on{background:#FFFFFF!important;color:#14110E!important}' +
  'html body :is(.mode-selector .mode-btn.mode-btn,#frameTabs .vtab.vtab,.set-tabs .vtab.vtab){min-height:2.125rem!important}' +
  'html body .mode-selector .mode-btn.mode-btn:is(.active,[aria-current=page],[aria-current=true]){background:rgba(118,118,128,.09)!important}' +
  'html body .ovf-row.has-pill > :is(.vtab,button,a).vtab{background:none!important}';
  (document.head || document.documentElement).appendChild(st); } catch (e) {} })();
(function () { try { var st = document.createElement('style'); st.textContent = 'html{-webkit-text-size-adjust:100%;text-size-adjust:100%}'; (document.head || document.documentElement).appendChild(st); } catch (e) {} })();
(function () {
  var OLD_NAME = /INTUITY/g;
  var NEW_NAME = 'Be2FIRST';
  var REBRAND = false;

  /* Every class a page has ever used for the name. Add to this list, never
     to the pages. */
  var BRAND_SLOTS = [
    '.app-title', '.brand', '.nav-title', '.brand-name', '.brand-logo',
    '.header-brand-logo', '.brand-word', '.so-brand', '.anatomy-brand',
    '.g-brand', '.logo-word'
  ].join(',');

  var MARK_HTML =
    '<span class="be2-big be2-top" aria-hidden="true">B<b class="be2-e">e</b>2</span>' +
    '<span class="be2-big be2-bot" aria-hidden="true">B<b class="be2-e">e</b>2</span>' +
    '<span class="be2-band" aria-hidden="true"><i>FIRST</i></span>';

  /* ── CSS: the mark (same geometry as intuity-shell.css §14, so pages that
        already load the shell look identical), the inline size, and the
        pre-paint veil. ── */
  var css =
    'html:not(.be2-ready) :is(' + BRAND_SLOTS + '){visibility:hidden}' +

    '.be2{--mid:.591em;--pivot:.486em;--gap:.36em;--tall:1.2;--e:1.3;' +
      'position:relative;display:block;width:max-content;margin:.1em auto .4em;' +
      "font-family:'Space Grotesk', system-ui, sans-serif;font-weight:700;" +
      'font-size:2.1rem;line-height:.98;letter-spacing:-.03em;' +
      'text-transform:none;text-indent:0;padding-right:.02em;color:#000}' +
    '.be2 :is(.big,.be2-big){display:block;margin:0;font:inherit;line-height:inherit;letter-spacing:inherit;color:inherit;' +
      'filter:drop-shadow(0 .04em .05em rgba(43,33,41,.24));' +
      'transform-origin:50% var(--pivot);transform:scaleY(var(--tall))}' +
    '.be2 :is(.e,.be2-e){display:inline-block;font-weight:700;transform-origin:50% .836em;transform:scaleY(var(--e))}' +
    '.be2 :is(.big.top,.be2-big.be2-top){clip-path:inset(0 0 calc(100% - (var(--pivot) + (var(--mid) - var(--gap) / 2 - var(--pivot)) / var(--tall))) 0)}' +
    '.be2 :is(.big.bot,.be2-big.be2-bot){position:absolute;left:0;top:0;' +
      'clip-path:inset(calc(var(--pivot) + (var(--mid) + var(--gap) / 2 - var(--pivot)) / var(--tall)) 0 0 0)}' +
    '.be2 .be2-band{background:none;border:0;border-radius:0;padding:0;margin:0;width:auto;box-shadow:none;' +
      'font-size:inherit;letter-spacing:normal;line-height:inherit;text-transform:none}' +
    '.be2 .be2-big,.be2 .be2-e{background:none;border:0;padding:0;box-shadow:none}' +
    '.be2 .be2-e{font-size:inherit;font-family:inherit;letter-spacing:inherit;text-transform:none;color:inherit}' +
    '.be2 :is(.band,.be2-band){position:absolute;left:0;right:0;top:calc(var(--mid) - var(--gap) / 2);height:var(--gap);' +
      'display:flex;align-items:center;justify-content:center}' +
    '.be2 :is(.band,.be2-band) i{font-style:normal;font-weight:700;font-size:.28em;letter-spacing:.28em;text-indent:.28em;' +
      'line-height:1;color:#5E7A70;-webkit-text-stroke:.06em #5E7A70;paint-order:stroke fill;position:relative;top:0}' +

    /* Inline: lives inside someone else's header, so it takes the host's
       ink (a dark bar keeps it visible) and never drops below a size at
       which the FIRST band is still legible. */
    /* .be2.be2-inline beats a host page's "span" or "b" rules (e.g. .title span),
       which would otherwise space the letters out and shrink the band. */
    '.be2.be2-inline{display:inline-block;vertical-align:middle;margin:0;letter-spacing:-.03em;line-height:.98;' +
      "font-family:'Space Grotesk',system-ui,sans-serif;font-weight:700;text-transform:none;" +
      'font-size:max(1.35em,1.25rem);color:inherit}' +
    '.be2.be2-inline :is(.big,.be2-big){color:inherit}' +
    /* Old hosts painted the name with gradient-clipped text. That would
       erase the mark, so the host gives it up. */
    '.be2-host{background:none!important;-webkit-text-fill-color:currentColor!important;' +
      'text-transform:none!important;letter-spacing:normal!important;opacity:1!important}' +
    '.be2-host.be2-on-dark{color:#F4EFE6!important}' +
    '.be2-host:not(.be2-on-dark){color:#000!important}' +
    '.be2-on-dark .be2 :is(.big,.be2-big){filter:none}' +

    'body[data-ground="dark"] .be2{color:var(--ink,#fff)}' +

    /* Centre the mark on the PAGE, not on the space left between a long
       back link and a short right corner ("← Sentence Structure" vs an
       empty spacer pushed it right). Equal outer columns do that. */
    /* Class set by run() only on a header-top laid out as flex, and kept at
       low specificity so a page that hides its header (embedded games)
       still wins. */
    '.header-top.be2-centre{display:grid;' +
      'grid-template-columns:minmax(0,1fr) auto minmax(0,1fr)}' +
    '.header-top.be2-centre>:first-child{justify-self:start}' +
    '.header-top.be2-centre>:last-child{justify-self:end}' +

    /* A compact header (mark beside the page name, a hairline between):
         <div class="brand be2-row"><span data-be2></span>
           <span class="be2-text">…the page's own title lines…</span></div> */
    '.be2-row{flex-direction:row!important;align-items:center!important;gap:.7rem!important}' +
    '.be2-row>[data-be2]{display:flex;align-items:center;padding-right:.7rem;' +
      'border-right:1px solid var(--rule,rgba(20,17,14,.14))}' +
    '.be2-row>[data-be2].be2-on-dark{border-right-color:rgba(244,239,230,.2)}' +
    '.be2-row>[data-be2] .be2{font-size:1.3rem}' +
    '@media(max-width:420px){.be2-row{gap:.5rem!important}.be2-row>[data-be2]{padding-right:.5rem}' +
      '.be2-row>[data-be2] .be2{font-size:1.1rem}}' +
    '.be2-row>.be2-text{display:flex;flex-direction:column;gap:1px}' +
    /* ONE SMOOTH STEP BETWEEN SCREENS (19 Nov 2026, the owner: "smooth transition
       and consistency between screens"). intuity-shell.css already asks for a
       cross-document fade, but a fade needs BOTH pages to ask, and the home menu
       and six Writing pages do not load the shell, so every step to and from the
       menu was a hard cut. Every page loads this file, so the request lives here
       too. Same timing as the shell's. */
    '@view-transition{navigation:auto}' +
    '::view-transition-group(root){animation-duration:.22s;animation-timing-function:cubic-bezier(.2,.8,.2,1)}' +
    '@media (prefers-reduced-motion:reduce){@view-transition{navigation:none}}';

  /* The mark is drawn in Space Grotesk. A page that doesn't load it would
     draw the mark in a fallback face, so fetch it here when it's missing. */
  if (!document.querySelector('link[href*="Space+Grotesk"],link[href*="Space Grotesk"]')) {
    var font = document.createElement('link');
    font.rel = 'stylesheet';
    font.href = 'https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700&display=block';
    (document.head || document.documentElement).appendChild(font);
  }

  /* The shared system rules (hit areas, mode row, end card) live in their own
     stylesheet so they can be read and changed without touching this file. */
  if (!document.querySelector('link[href*="/tools/be2-system.css"]')) {
    var sys = document.createElement('link');
    sys.rel = 'stylesheet';
    sys.href = '/tools/be2-system.css?v=20261108';
    (document.head || document.documentElement).appendChild(sys);
  }

  /* Progress: the streak and the review deck every activity reports to. */
  if (!window.Be2 && !document.querySelector('script[src*="/tools/be2-progress.js"]')) {
    var prog = document.createElement('script');
    prog.src = '/tools/be2-progress.js?v=20261211a';
    (document.head || document.documentElement).appendChild(prog);
  }

  var style = document.createElement('style');
  style.id = 'be2-brand';
  style.textContent = css;
  (document.head || document.documentElement).appendChild(style);

  function makeMark(inline) {
    var m = document.createElement(inline ? 'span' : 'div');
    m.className = inline ? 'be2 be2-inline' : 'be2';
    m.setAttribute('role', 'img');
    m.setAttribute('aria-label', NEW_NAME);
    m.innerHTML = MARK_HTML;
    return m;
  }

  /* Is the first solid background behind el dark? Decides the inline ink. */
  function onDark(el) {
    for (var n = el.parentElement; n; n = n.parentElement) {
      var c = getComputedStyle(n).backgroundColor.match(/[\d.]+/g);
      if (c && (c.length < 4 || +c[3] > 0.5)) {
        return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) < 128;
      }
    }
    return false;
  }

  function swapText(el) {
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    var n;
    while ((n = w.nextNode())) {
      if (OLD_NAME.test(n.nodeValue)) n.nodeValue = n.nodeValue.replace(OLD_NAME, NEW_NAME);
      OLD_NAME.lastIndex = 0;
    }
  }

  function run() {
    if (REBRAND) {
    if (OLD_NAME.test(document.title)) document.title = document.title.replace(OLD_NAME, NEW_NAME);
    OLD_NAME.lastIndex = 0;
       
    /* An explicit placeholder, for headers that never carried the old name:
         <span data-be2></span>   → compact mark
       Put it where the mark should sit; the page's own text stays. */
    var marks = document.querySelectorAll('[data-be2]');
    for (var k = 0; k < marks.length; k++) {
      var h = marks[k];
      if (h.querySelector('.be2')) continue;
      h.classList.add('be2-host');
      if (onDark(h)) h.classList.add('be2-on-dark');
      h.appendChild(makeMark(true));
    }

    var slots = document.querySelectorAll(BRAND_SLOTS);
    for (var i = 0; i < slots.length; i++) {
      var el = slots[i];
      if (el.closest('.be2')) continue;               /* already the mark */
      var t = el.textContent.trim();
      if (t === 'INTUITY' || t === NEW_NAME) {
        if (el.classList.contains('app-title')) {
          var mark = makeMark(false);
          if (el.id) mark.id = el.id;
          el.replaceWith(mark);
        } else {
          el.textContent = '';
          el.classList.add('be2-host');
          if (onDark(el)) el.classList.add('be2-on-dark');
          el.appendChild(makeMark(true));
        }
      } else if (t.indexOf('INTUITY') !== -1) {
        swapText(el);
      }
    }
        }

         if (!REBRAND) {
      if (/Be2FIRST/.test(document.title)) document.title = document.title.replace(/Be2FIRST/g, 'INTUITY');
      var marks2 = document.querySelectorAll('.be2');
      for (var m = 0; m < marks2.length; m++) {
        var mk = marks2[m];
        if (mk.tagName === 'DIV') {
          var back = document.createElement('div');
          back.className = 'app-title';
          if (mk.id) back.id = mk.id;
          back.textContent = 'INTUITY';
          mk.replaceWith(back);
        } else {
          mk.replaceWith(document.createTextNode('INTUITY'));
        }
      }
    }
     
    var tops = document.querySelectorAll('.header-top');
    for (var j = 0; j < tops.length; j++) {
      var ht = tops[j];
      if (ht.children.length === 3 && ht.querySelector(':scope > .header-title > .be2') &&
          getComputedStyle(ht).display === 'flex') ht.classList.add('be2-centre');
    }

    tagHits();
    document.documentElement.classList.add('be2-ready');
  }

  /* ── Hit areas: every control smaller than 44px on a touch screen gets an
     invisible larger target, drawn on whichever pseudo-element is free. ── */
  var HIT = 'button,a[href],[role=button],[onclick],input[type=checkbox],input[type=radio],select,label[for]';
  function tagHits() {
    if (!window.matchMedia || !matchMedia('(pointer: coarse)').matches) return;
    var els = document.querySelectorAll(HIT);
    for (var i = 0; i < els.length; i++) {
      var e = els[i];
      if (e.classList.contains('be2-hit') || e.classList.contains('be2-nohit')) continue;
      var r = e.getBoundingClientRect();
      if (!r.width || !r.height || (r.width >= 44 && r.height >= 44)) continue;
      var cs = getComputedStyle(e);
      var before = getComputedStyle(e, '::before').content, after = getComputedStyle(e, '::after').content;
      var freeB = !before || before === 'none' || before === 'normal';
      var freeA = !after || after === 'none' || after === 'normal';
      if (!freeB && !freeA) continue;               /* both in use: leave it alone */
      e.classList.add('be2-hit', freeB ? 'be2-hit-b' : 'be2-hit-a');
      if (cs.position === 'static') e.classList.add('be2-pos');
      e.style.setProperty('--be2-hy', -Math.max(0, Math.ceil((44 - r.height) / 2)) + 'px');
      e.style.setProperty('--be2-hx', -Math.max(0, Math.min(8, Math.ceil((44 - r.width) / 2))) + 'px');
    }
  }
  /* Pages build most of their controls after loading data, so look again
     whenever the page adds content (at most once per animation frame). */
  var pending = false;
  try {
    new MutationObserver(function () {
      if (pending) return; pending = true;
      requestAnimationFrame(function () { pending = false; tagHits(); });
    }).observe(document.documentElement, { childList: true, subtree: true });
  } catch (e) {}

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run);
  else run();
  /* Never leave a header invisible if something above throws. */
  setTimeout(function () { document.documentElement.classList.add('be2-ready'); }, 1500);
})();

/* LEARN · PRACTISE · PLAY: the long mode rows, grouped (tools/mode-groups.js) */
(function(){ try{ var s=document.createElement('script'); s.src='/tools/mode-groups.js?v=17'; (document.head||document.documentElement).appendChild(s); }catch(e){} })();

/* ONE CARD: every pop-up in one square style (tools/intuity-cards.css).
   To bring the old looks back, delete this block. */
(function(){ try{
  if(!document.querySelector('link[href*="/tools/intuity-cards.css"]')){
    var l=document.createElement('link'); l.rel='stylesheet'; l.href='/tools/intuity-cards.css?v=4';
    (document.head||document.documentElement).appendChild(l); }
  /* a grammar Explore card open inside its slides: hide the slides' own ✕ */
  window.addEventListener('message',function(e){ if(e.data&&e.data.intuity==='cardOpen') document.documentElement.classList.toggle('card-open-inside',!!e.data.open); });
  /* the slides closed with a card still open: the slides' ✕ comes back */
  document.addEventListener('DOMContentLoaded',function(){ var sl=document.getElementById('slides'); if(!sl) return;
    new MutationObserver(function(){ if(!sl.classList.contains('open')) document.documentElement.classList.remove('card-open-inside'); }).observe(sl,{attributes:true,attributeFilter:['class']}); });
  /* THE RESULT (3 Nov): a bare finish overlay gets its card, and the score
     takes the emoji's place — the number is the reward */
  function result(){
    [].slice.call(document.querySelectorAll('.overlay')).forEach(function(o){
      if(!o.querySelector('.ov-title')||o.querySelector('.ov-card')) return;
      var c=document.createElement('div'); c.className='ov-card';
      while(o.firstChild) c.appendChild(o.firstChild); o.appendChild(c); });
    var em=document.getElementById('ovEm'), sc=document.getElementById('ovScore'); if(!em||!sc||em.__res) return; em.__res=true;
    /* 28 Nov 2026 (a pupil's-eye audit: a giant 0% is a blow): the big number is the marks, "2 / 12";
       the percentage stays in the small line under the title */
    function sync(){ var t=sc.textContent||'', m=t.match(/(\d+)\s*%/), f=t.match(/(\d+)\s*\/\s*(\d+)/), v='';
      if(f&&+f[2]) v=f[1]+'\u2009/\u2009'+f[2]; else if(m) v=m[1]+'%';
      if(em.textContent!==v) em.textContent=v; }
    var mo=new MutationObserver(sync); mo.observe(sc,{childList:true,characterData:true,subtree:true}); mo.observe(em,{childList:true,characterData:true,subtree:true});
    sync();
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',result); else result();
}catch(e){} })();

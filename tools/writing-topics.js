/* INTUITY · WRITING TOPICS (7 Dec 2026, the owner: "in the original format, the mode tabs provided the topics like food,
   TV, concerts, books, film; this is no longer available… the Samples and Write it pages both benefit from these; all task
   types as well"). One short topic for each question of each task, shared by 02 Samples (samples.html) and 07 Write's
   question picker (write.html), so a pupil can go straight to what he wants to read or write about. The row is the app's
   which-one row in the header (rule 1: words, the chosen one on the flat light grey pill): it shows the topic of the text
   or question in hand, and a tap goes to the first one of that topic; ‹ › still walk them all.
   A new question joins by its id here (Samples and Write it share ids; an email is formal or informal by its id).
   Include:  <script src="/tools/writing-topics.js?v=1"></script>   then  WTOPICS.row(el, task, ids, current, pick) */
(function () {
  'use strict';
  var T = {
    essays: {
      order: ['Technology', 'Environment', 'School', 'Work', 'People', 'Society', 'Health', 'Sport'],
      of: { 'technology-social-interaction': 'Technology', 'phones-school': 'Technology', 'online-shopping': 'Technology', 'technology-future': 'Technology', 'social-media-addiction': 'Technology',
        'endangered-animals': 'Environment', 'environment-pollution': 'Environment', 'protect-environment': 'Environment', 'electric-cars': 'Environment',
        'learning-languages': 'School', 'learning-history': 'School', 'online-learning': 'School', 'school-uniform': 'School', 'homework': 'School',
        'part-time-jobs': 'Work',
        'friends-vs-family': 'People', 'city-countryside': 'People', 'helping-others': 'People', 'family-size': 'People',
        'life-better-today': 'Society', 'fashion-industry': 'Society', 'advertising-society': 'Society', 'advertising-children': 'Society', 'film-star-fame': 'Society',
        'childhood-obesity': 'Health', 'pets-wellbeing': 'Health',
        'school-sports': 'Sport' }
    },
    emails: { order: ['Formal', 'Informal'] },
    reviews: {
      order: ['Films', 'TV', 'Books', 'Food', 'Concerts', 'Games', 'Apps', 'Holidays', 'Places'],
      of: { 'film-intern': 'Films', 'ocean-documentary': 'TV', 'lonely-planet-spain': 'Books', 'atomic-habits-book': 'Books',
        'italian-restaurant-meal': 'Food', 'restaurant-anniversary': 'Food', 'ed-sheeran-concert': 'Concerts', 'stardew-valley-game': 'Games',
        'duolingo-app': 'Apps', 'surf-camp-portugal': 'Holidays', 'fun-place': 'Places' }
    },
    reports: {
      order: ['School', 'Trips', 'Local', 'Work'],
      of: { 'school-facilities': 'School', 'library-services': 'School', 'cafeteria-services': 'School', 'environmental-initiative': 'School',
        'exchange-programme': 'Trips', 'school-trip': 'Trips', 'language-course': 'Trips',
        'sports-facilities': 'Local', 'youth-club': 'Local', 'work-experience': 'Work' }
    },
    articles: {
      order: ['Changes', 'Fame', 'Technology', 'Places', 'Health', 'Free time', 'Friends', 'School', 'Music'],
      of: { changes: 'Changes', famous: 'Fame', technology: 'Technology', place: 'Places', health: 'Health', 'free-time': 'Free time',
        friend: 'Friends', 'school-day': 'School', music: 'Music' }
    },
    story: {
      order: ['The Postman', 'Diving', 'The Mountain', 'The Flight', 'The Ticket', 'The Match', 'The Old House', 'Lost in the City', 'The Audition', 'The Box'],
      of: { s_matt: 'The Postman', q_matt: 'The Postman', s_tom: 'Diving', q_tom: 'Diving', s_jack: 'The Mountain', q_jack: 'The Mountain', s_emma: 'The Flight', q_emma: 'The Flight',
        s_lucy: 'The Ticket', q_lucy: 'The Ticket', s_ben: 'The Match', q_ben: 'The Match', s_sara: 'The Old House', q_sara: 'The Old House',
        s_dan: 'Lost in the City', q_dan: 'Lost in the City', s_ana: 'The Audition', q_ana: 'The Audition', s_leo: 'The Box', q_leo: 'The Box' }
    }
  };
  function of(task, id) {
    id = String(id || '');
    if (task === 'emails') return /informal|-i$/.test(id) ? 'Informal' : 'Formal';
    var t = T[task]; return (t && t.of && t.of[id]) || '';
  }
  var css = false;
  function style() {
    if (css) return; css = true;
    var s = document.createElement('style');
    s.textContent = '.wt-row{display:flex;gap:2px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;padding:2px 12px 8px;justify-content:safe center}' +
      '.wt-row::-webkit-scrollbar{display:none}' +
      '.wt-row button{flex:none;border:0;background:none;border-radius:999px;padding:.5rem .7rem;font:700 .66rem/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:#4A4541;cursor:pointer;-webkit-tap-highlight-color:transparent}' +
      '.wt-row button.on{background:rgba(118,118,128,.12);color:#14110E}' +
      '.wt-row button:focus-visible{outline:2px solid #C2956E;outline-offset:2px}' +
      '.wt-row[hidden]{display:none}';
    document.head.appendChild(s);
  }
  /* el: the row; ids: the page's items in order; current: the id in hand; pick(index): go to that item */
  function row(el, task, ids, current, pick) {
    if (!el) return; style();
    var have = {}; ids.forEach(function (id) { var t = of(task, id); if (t) have[t] = 1; });
    var order = ((T[task] && T[task].order) || []).filter(function (t) { return have[t]; });
    if (order.length < 2) { el.hidden = true; el.innerHTML = ''; return; }
    var now = of(task, current);
    el.hidden = false; el.setAttribute('aria-label', 'Topics');
    el.innerHTML = order.map(function (t) { return '<button type="button" data-t="' + t + '"' + (t === now ? ' class="on" aria-current="true"' : '') + '>' + t + '</button>'; }).join('');
    [].forEach.call(el.querySelectorAll('button'), function (b) {
      b.onclick = function () { var t = b.dataset.t, k = -1;
        if (t === now) return;
        ids.some(function (id, j) { if (of(task, id) === t) { k = j; return true; } return false; });
        if (k > -1) pick(k); };
    });
    /* the topic in hand is brought to the middle of the row (10 Dec 2026: on Write it it sat off-screen, so the row lit nothing
       a pupil could see); again after the page's ‹ › arrows have drawn, which can reset the row's scroll */
    var on = el.querySelector('.on'), mid = function () { if (on && el.clientWidth) el.scrollLeft = on.offsetLeft - (el.clientWidth - on.offsetWidth) / 2; };
    mid(); if (window.requestAnimationFrame) requestAnimationFrame(mid); setTimeout(mid, 250); setTimeout(mid, 800);
  }
  window.WTOPICS = { of: of, row: row, topics: T };
})();

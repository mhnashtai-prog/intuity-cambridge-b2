/* ═══ CHALLENGE GAME · THE NOTES (Your own idea) ════════════════════════
   Challenge 1's Your own idea (owner, 7 Dec 2026: "the screen gives them a question with two ideas and then
   a choice of three ideas that they can select one from, the one closest to the question"; it replaced four
   pendulums the pupils found "incomprehensible"). The exam paper as it is printed: the question in its box,
   "Write about: 1. … 2. … 3. ……… (your own idea)", and three ideas under it as low grey pills. The idea he
   taps flies into line 3. Right: line 3 keeps it in sage. Not yet: his pill is marked not yet (never
   crossed), the right idea takes line 3, and the card says why in the feedback.
   The two ideas that are not right are the slips B2 writers make: a note said again in other words, and an
   idea that does not answer this question (or a story, not a point). Written by hand per essay
   (tools/build-skills-board.py, OWN).
   Round: { question, notes:[2], options:[3], answer, note }
   ═══════════════════════════════════════════════════════════════════════ */
(function(){
  const K = window.GameKit;
  K.style('gk-notes', `
.nt-paper{margin:.2rem 0 1rem;padding:14px 16px 12px;border:1px solid #D9D1C5;background:#FFFDF9;border-radius:4px}
.nt-q{margin:0 0 .7rem;font:500 clamp(15.5px,4.3vw,17px)/1.45 Geist,system-ui,sans-serif;color:#14110E}
.nt-w{margin:0 0 .3rem;font:600 10px/1 'Geist Mono',monospace;letter-spacing:.18em;text-transform:uppercase;color:#8A837A}
.nt-ol{list-style:none;margin:0;padding:0}
.nt-ol li{display:grid;grid-template-columns:1.4rem 1fr;align-items:baseline;padding:5px 0;font:400 clamp(15.5px,4.3vw,17px)/1.4 Geist,system-ui,sans-serif;color:#2E2A26}
.nt-ol li b{font:600 .78rem/1 'Geist Mono',monospace;color:#8A837A}
.nt-slot{display:inline-block;min-width:9.5em;border-bottom:2px dotted #B0865C;color:#8A837A;font-style:italic;transition:background .3s,color .3s}
.nt-slot.full{font-style:normal;color:#14110E;border-bottom-color:transparent;background:rgba(176,134,92,.18);padding:0 4px;border-radius:3px}
.nt-slot.ok{background:rgba(111,143,128,.28)}
.nt-opts{display:grid;gap:8px;margin:.2rem 0 0}
.nt-o{min-height:46px;border:0;border-radius:999px;padding:.55rem 1.1rem;background:rgba(118,118,128,.12);font:500 15px/1.25 Geist,system-ui,sans-serif;color:#14110E;text-align:center;cursor:pointer;transition:opacity .25s,background .25s}
.nt-o.gone{opacity:0}
.nt-o.ok{background:rgba(111,143,128,.28)}
.nt-o.ny{background:none;box-shadow:inset 0 0 0 1.5px #B0865C;color:#6B4E2E}
.nt-done .nt-o{cursor:default}
.nt-done .nt-o:not(.ok):not(.ny){opacity:.45}
.nt-fly{position:fixed;z-index:2000;margin:0;pointer-events:none;border-radius:999px;background:rgba(176,134,92,.22);font:500 15px/1.25 Geist,system-ui,sans-serif;color:#14110E;
  padding:.3rem .6rem;transition:transform .5s cubic-bezier(.2,.8,.2,1),opacity .2s .45s}
@media(prefers-reduced-motion:reduce){.nt-fly{transition:none}}`);

  (window.ChallengeGames = window.ChallengeGames || {}).notes = {
    title:'The notes', kind:'exam', skill:'receptive',
    accepts: r => r.game === 'notes' && Array.isArray(r.notes) && Array.isArray(r.options),
    solution: r => r.answer,
    render(host, r, ctx){
      const opts = ctx.shuffle(r.options);
      host.innerHTML = `<p class="cg-prompt">${ctx.esc(r.ask || 'Which idea would you write about in your third paragraph? Tap it.')}</p>
        <div class="nt-paper"><p class="nt-q">${ctx.esc(r.question)}</p><p class="nt-w">Write about</p>
          <ol class="nt-ol"><li><b>1.</b><span>${ctx.esc(r.notes[0])}</span></li><li><b>2.</b><span>${ctx.esc(r.notes[1])}</span></li>
          <li><b>3.</b><span><span class="nt-slot" id="ntSlot">……… (your own idea)</span></span></li></ol></div>
        <div class="nt-opts">${opts.map(o => `<button type="button" class="nt-o" data-o="${ctx.esc(o)}">${ctx.esc(o)}</button>`).join('')}</div>`;
      const slot = host.querySelector('#ntSlot'), bs = [...host.querySelectorAll('.nt-o')];
      const fill = (t, ok) => { slot.textContent = t; slot.classList.add('full'); if (ok) slot.classList.add('ok'); };
      const pick = b => {
        if (host.dataset.locked) return; host.dataset.locked = '1'; host.classList.add('nt-done');
        const o = b.dataset.o, ok = o === r.answer, right = bs.find(x => x.dataset.o === r.answer);
        const end = () => {
          fill(o, ok);
          if (ok) b.classList.add('ok');
          else { b.classList.add('ny'); right.classList.add('ok'); setTimeout(() => { fill(r.answer, true); }, 650); }
          ctx.answer(ok, o);
        };
        /* the idea flies into line 3 */
        const a = b.getBoundingClientRect(), z = slot.getBoundingClientRect();
        if (matchMedia('(prefers-reduced-motion: reduce)').matches || !a.width) { end(); return; }
        const f = document.createElement('span'); f.className = 'nt-fly'; f.textContent = o;
        f.style.left = (a.left + a.width / 2) + 'px'; f.style.top = (a.top + a.height / 2) + 'px'; f.style.transform = 'translate(-50%,-50%)';
        document.body.appendChild(f); b.classList.add('gone');
        requestAnimationFrame(() => requestAnimationFrame(() => {
          f.style.transform = `translate(${z.left - (a.left + a.width / 2)}px,${z.top + z.height / 2 - (a.top + a.height / 2)}px) translate(0,-50%)`;
          f.style.opacity = '0'; }));
        setTimeout(() => { f.remove(); b.classList.remove('gone'); end(); }, 520);
      };
      bs.forEach(b => b.onclick = () => pick(b));
    }
  };
})();

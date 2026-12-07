/* ═══ CHALLENGE GAME · SWIPE ════════════════════════════════════════════
   Either or, on Revision's tilting deck (owner, 5 Dec 2026: "this simple
   idea of cards tilting is effective and attention grabbing"): four cards
   fanned, the one in play straight on top. Swipe it, or tap a side, and it
   flies there. Right: the next card comes up. Not yet: the card stays, says
   which side it belongs to and why, and the tile is settled (one go a tile,
   as on every ring).
   Receptive. Round: { left, right, cards: [{ t, side: 0|1, why, up? }], note }
   Agreement: see choose.js.
   ═══════════════════════════════════════════════════════════════════════ */
(function(){
  const K = window.GameKit;
  K.style('gk-swipe', `
.sw-deck{position:relative;height:15rem;margin:.3rem 0 .2rem}
.sw-c{position:absolute;left:5%;right:5%;top:50%;background:#FAF8F4;border:1px solid #DDD7CD;border-radius:6px;padding:16px 18px 18px;box-sizing:border-box;
  box-shadow:0 1px 0 rgba(20,17,14,.05),0 22px 40px -26px rgba(20,17,14,.55);transform-origin:50% 140%;will-change:transform;
  transition:transform .42s cubic-bezier(.2,.8,.2,1),opacity .35s;touch-action:pan-y;user-select:none;-webkit-user-select:none}
.sw-c i{display:block;width:24px;height:7px;background:#B0865C;margin-bottom:10px}
.sw-c small{display:block;font:500 10px/1 'Geist Mono',monospace;letter-spacing:.2em;text-transform:uppercase;color:#8A837A;margin-bottom:8px}
.sw-c p{margin:0;font:400 clamp(16.5px,4.6vw,19px)/1.42 Geist,system-ui,sans-serif;color:#3A3530}
.sw-c.back p{opacity:0}
.sw-c.top{cursor:grab}.sw-c.drag{transition:none}
.sw-c.ok small{color:#4F6E63}.sw-c.ny small{color:#9A6A3C}
.sw-c .sw-why{margin:10px 0 0;padding:10px 0 0;border-top:1px solid #E2DBD1;font:400 13.5px/1.45 Geist,system-ui,sans-serif;color:#4A4541}
.sw-c .sw-why b{color:#14110E;font-weight:650}
.sw-side{position:absolute;top:2px;font:600 10px 'Geist Mono',monospace;letter-spacing:.2em;text-transform:uppercase;color:#14110E;opacity:0;transition:opacity .15s}
.sw-side.l{left:2px}.sw-side.r{right:2px}
.sw-btns{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:.4rem 0 0}
.sw-b{min-height:48px;border-radius:999px;border:0;background:rgba(118,118,128,.14);font:600 .72rem/1 'Geist Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:#14110E;cursor:pointer}
.sw-b:disabled{opacity:.45;cursor:default}
.sw-n{margin:.5rem 0 0;text-align:center;font:500 9.5px 'Geist Mono',monospace;letter-spacing:.22em;text-transform:uppercase;color:#8A837A}
@media(prefers-reduced-motion:reduce){.sw-c{transition:opacity .2s}}`);

  const FAN = [[-18, 12, -4], [16, 7, 3.2], [-30, 20, -7]];
  (window.ChallengeGames = window.ChallengeGames || {}).swipe = {
    title:'Swipe', kind:'game', skill:'receptive',
    accepts: r => r.game === 'either' && Array.isArray(r.cards) && r.cards.length >= 2 && r.left && r.right,
    solution: r => { const c = r.cards[r._at || 0] || r.cards[0]; return c.t + ' → ' + (c.side ? r.right : r.left); },
    render(host, r, ctx){
      const cards = r.cards, n = cards.length; let at = 0, busy = false;
      r._at = 0;
      host.innerHTML = `<p class="cg-prompt">${ctx.esc(r.left)} or ${ctx.esc(r.right)}? Swipe each card to its side.</p>
        <div class="sw-deck" id="swDeck"><span class="sw-side l">‹ ${ctx.esc(r.left)}</span><span class="sw-side r">${ctx.esc(r.right)} ›</span></div>
        <div class="sw-btns"><button class="sw-b" type="button" id="swL">‹ ${ctx.esc(r.left)}</button><button class="sw-b" type="button" id="swR">${ctx.esc(r.right)} ›</button></div>
        <p class="sw-n" id="swN"></p>`;
      const deck = host.querySelector('#swDeck'), bL = host.querySelector('#swL'), bR = host.querySelector('#swR'), cnt = host.querySelector('#swN');
      const sl = deck.querySelector('.sw-side.l'), sr = deck.querySelector('.sw-side.r');
      const lock = () => { host.dataset.locked = '1'; bL.disabled = bR.disabled = true; };
      function deal(){
        deck.querySelectorAll('.sw-c').forEach(x => x.remove());
        for (let j = Math.min(3, n - at - 1); j >= 0; j--){
          const c = cards[at + j], el = document.createElement('div');
          el.className = 'sw-c' + (j ? ' back' : ' top');
          el.innerHTML = `<i></i><small>Card ${at + j + 1} of ${n}</small><p>${ctx.esc(c.t)}</p>`;
          const f = j ? FAN[j - 1] : FAN[0];
          el.style.transform = `translate(${f[0]}px,calc(-50% + ${f[1]}px)) rotate(${f[2]}deg)`; el.style.zIndex = 10 - j;
          deck.appendChild(el);
        }
        const top = deck.querySelector('.sw-c.top');
        requestAnimationFrame(() => requestAnimationFrame(() => { top.style.transform = 'translate(0,-50%) rotate(0deg)'; }));
        grab(top);
        cnt.textContent = at ? at + ' of ' + n + ' sorted' : '';
      }
      /* 7 Dec 2026 (the pupils: a touch on the screen counted as an answer): only a clear sideways swipe
         answers, at least 90 px and twice as far across as down; a scroll the browser takes over
         (pointercancel) or a drift while reading puts the card back and answers nothing */
      function grab(el){
        let x0 = null, y0 = 0, dx = 0, dy = 0;
        const back = () => { el.style.transform = 'translate(0,-50%) rotate(0deg)'; };
        el.addEventListener('pointerdown', e => { if (busy || host.dataset.locked) return; x0 = e.clientX; y0 = e.clientY; dx = dy = 0; el.classList.add('drag'); try { el.setPointerCapture(e.pointerId); } catch (er) {} });
        el.addEventListener('pointermove', e => { if (x0 == null) return; dx = e.clientX - x0; dy = e.clientY - y0;
          const across = Math.abs(dx) > Math.abs(dy) ? dx : 0;
          el.style.transform = `translate(${across}px,-50%) rotate(${across / 16}deg)`;
          sl.style.opacity = across < -20 ? Math.min(1, -across / 90) : 0; sr.style.opacity = across > 20 ? Math.min(1, across / 90) : 0; });
        const end = sure => { if (x0 == null) return; x0 = null; el.classList.remove('drag'); sl.style.opacity = sr.style.opacity = 0;
          if (sure && Math.abs(dx) >= 90 && Math.abs(dx) > 2 * Math.abs(dy)) pick(dx > 0 ? 1 : 0); else back(); };
        el.addEventListener('pointerup', () => end(true)); el.addEventListener('pointercancel', () => end(false));
      }
      const fly = (el, side) => { el.style.transform = `translate(${side ? 130 : -130}%,-46%) rotate(${side ? 22 : -22}deg)`; el.style.opacity = 0; };
      function pick(side){
        if (busy || host.dataset.locked) return; busy = true;
        const c = cards[at], el = deck.querySelector('.sw-c.top'), name = c.side ? r.right : r.left;
        r._at = at;
        if (side === c.side){
          el.classList.add('ok'); el.querySelector('small').textContent = 'Right · ' + name;
          setTimeout(() => { fly(el, side); setTimeout(() => {
            at++; busy = false;
            if (at >= n){ cnt.textContent = 'All ' + n + ' sorted'; ctx.answer(true, n + ' of ' + n); lock(); }
            else deal(); }, 300); }, 380);
          return;
        }
        el.style.transform = 'translate(0,-50%) rotate(0deg)';
        el.classList.add('ny'); el.querySelector('small').textContent = 'Not yet · ' + name;
        const w = document.createElement('p'); w.className = 'sw-why';
        w.innerHTML = ctx.esc(c.why || '') + (c.up ? '<br>Formal: <b>' + ctx.esc(c.up) + '</b>' : '');
        el.appendChild(w); busy = false;
        if (!ctx.answer(false, c.t + ' → ' + (side ? r.right : r.left))) lock();
      }
      bL.onclick = () => pick(0); bR.onclick = () => pick(1);
      deal();
    }
  };
})();

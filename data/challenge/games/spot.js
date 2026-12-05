/* ═══ CHALLENGE GAMES · SPOT IT (evidence, refer) ═══════════════════════
   Two skills tiles for Writing's Challenge 1 (5 Dec 2026), both one tap:
   · evidence — Reading's evidence light: a short paragraph, its sentences
     tappable; the chosen one lights with a sweep. Round:
     { sentences:[…], answer:<index>, note }
   · refer — "What does this refer to?": two sentences, the pointing word
     marked, three or four phrases before it tappable; a line draws from the
     pointing word back to the phrase chosen. Round:
     { text:"Many {{teenagers}} own {{a phone}}. [[It]] helps them…", answer:<index>, note }
   One try, as every tile of the Challenge: the answer shows straight after
   (the right one in sage, his own choice marked not yet, never crossed).
   ═══════════════════════════════════════════════════════════════════════ */
(function(){
  const K = window.GameKit;
  K.style('gk-spot', `
.sp-para{margin:.4rem 0 .3rem;font:400 clamp(16px,4.4vw,18px)/1.62 Geist,system-ui,sans-serif;color:#2E2A26}
.sp-s{cursor:pointer;border-radius:3px;padding:1px 0;background:linear-gradient(90deg,rgba(176,134,92,.22),rgba(176,134,92,.22)) no-repeat 0 100%/0 0;
  transition:background-size .45s cubic-bezier(.2,.8,.2,1);box-decoration-break:clone;-webkit-box-decoration-break:clone}
.sp-s:hover{background-size:100% 2px}
.sp-s.on{background-size:100% 100%}
.sp-s.ok{background-image:linear-gradient(90deg,rgba(111,143,128,.30),rgba(111,143,128,.30));background-size:100% 100%}
.sp-s.ny{background-size:100% 2px;background-image:linear-gradient(90deg,#B0865C,#B0865C)}
.sp-done .sp-s{cursor:default}
.rf-wrap{position:relative;margin:.5rem 0 .3rem}
.rf-text{position:relative;z-index:1;font:400 clamp(16px,4.4vw,18px)/1.9 Geist,system-ui,sans-serif;color:#2E2A26}
.rf-c{cursor:pointer;border-bottom:2px dotted #B0865C;padding:0 1px;transition:background .25s}
.rf-c:hover{background:rgba(176,134,92,.12)}
.rf-c.ok{background:rgba(111,143,128,.28);border-bottom-color:transparent}
.rf-c.ny{border-bottom:2px solid #B0865C}
.rf-p{font-weight:700;color:#14110E;background:#EFE3D3;padding:1px 4px;border-radius:3px}
.rf-svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:2;overflow:visible}
.rf-svg path{fill:none;stroke:#B0865C;stroke-width:2.2;stroke-linecap:round;transition:stroke-dashoffset .6s cubic-bezier(.2,.8,.2,1)}
.rf-svg path.ok{stroke:#6F8F80}
.rf-done .rf-c{cursor:default}
@media(prefers-reduced-motion:reduce){.sp-s,.rf-svg path{transition:none}}`);

  const G = window.ChallengeGames = window.ChallengeGames || {};
  const lock = (host, cls) => { host.dataset.locked = '1'; host.classList.add(cls); };

  G.evidence = {
    title:'Spot it', kind:'exam', skill:'receptive',
    solution: r => r.sentences[r.answer],
    render(host, r, ctx){
      host.innerHTML = `<p class="cg-prompt">${ctx.esc(r.prompt || 'Tap the sentence.')}</p>
        <p class="sp-para">${r.sentences.map((s, i) => `<span class="sp-s" data-i="${i}" role="button" tabindex="0">${ctx.esc(s)}</span>`).join(' ')}</p>`;
      const ss = [...host.querySelectorAll('.sp-s')];
      const pick = i => {
        if (host.dataset.locked) return;
        ss[i].classList.add('on');
        const ok = i === r.answer;
        setTimeout(() => {
          ss[r.answer].classList.add('ok'); if (!ok) ss[i].classList.add('ny');
          lock(host, 'sp-done'); ctx.answer(ok, r.sentences[i]);
        }, 420);
      };
      ss.forEach((el, i) => { el.onclick = () => pick(i); el.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(i); } }; });
    }
  };

  G.refer = {
    title:'Point back', kind:'exam', skill:'receptive',
    solution: r => (r.text.match(/\{\{([^}]+)\}\}/g) || [])[r.answer].replace(/[{}]/g, ''),
    render(host, r, ctx){
      let k = 0;
      const html = ctx.esc(r.text)
        .replace(/\{\{([^}]+)\}\}/g, (m, t) => `<span class="rf-c" data-i="${k++}" role="button" tabindex="0">${t}</span>`)
        .replace(/\[\[([^\]]+)\]\]/, (m, t) => `<span class="rf-p" id="rfP">${t}</span>`);
      host.innerHTML = `<p class="cg-prompt">${ctx.esc(r.prompt || 'What does the word in bold point back to? Tap it.')}</p>
        <div class="rf-wrap"><div class="rf-text">${html}</div><svg class="rf-svg" aria-hidden="true"></svg></div>`;
      const wrap = host.querySelector('.rf-wrap'), svg = host.querySelector('.rf-svg'), P = host.querySelector('#rfP');
      const cs = [...host.querySelectorAll('.rf-c')];
      const line = (el, cls) => {
        const W = wrap.getBoundingClientRect(), a = P.getBoundingClientRect(), b = el.getBoundingClientRect();
        const x1 = a.left - W.left + a.width / 2, y1 = a.top - W.top, x2 = b.left - W.left + b.width / 2, y2 = b.top - W.top;
        const lift = Math.max(18, Math.abs(x2 - x1) / 4 + (y1 > y2 ? 10 : 22));
        const top = Math.min(y1, y2) - lift;
        const p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
        p.setAttribute('d', `M${x1},${y1} C${x1},${top} ${x2},${top} ${x2},${y2}`);
        if (cls) p.setAttribute('class', cls);
        svg.appendChild(p);
        const L = p.getTotalLength(); p.style.strokeDasharray = L; p.style.strokeDashoffset = L;
        requestAnimationFrame(() => requestAnimationFrame(() => { p.style.strokeDashoffset = 0; }));
      };
      const pick = i => {
        if (host.dataset.locked) return;
        const ok = i === r.answer; lock(host, 'rf-done');
        line(cs[i], ok ? 'ok' : '');
        setTimeout(() => {
          cs[r.answer].classList.add('ok');
          if (!ok) { cs[i].classList.add('ny'); line(cs[r.answer], 'ok'); }
          ctx.answer(ok, cs[i].textContent);
        }, 650);
      };
      cs.forEach((el, i) => { el.onclick = () => pick(i); el.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(i); } }; });
    }
  };
})();

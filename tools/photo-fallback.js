/* photo-fallback.js · 29 Nov 2026
   Speaking's photographs (and a few drills') load from images.unsplash.com. Many school networks
   block outside image sites; then Part 2 showed grey boxes of alt text and could not be done.
   When an outside photo fails, it becomes a card that describes it, the same size, so the pupil
   can still compare the two pictures. Loaded by be2-brand.js, and directly on Speaking's test page. */
(function () {
  if (window.__photoFallback) return; window.__photoFallback = 1;

  var css = '.pf-card{display:flex;flex-direction:column;justify-content:center;gap:.35rem;aspect-ratio:4/3;width:100%;box-sizing:border-box;' +
    'padding:.6rem .65rem;background:#E9E4DC;border-radius:6px;color:#2B2724;text-align:left}' +
    '.pf-card .pf-k{font:600 .56rem/1 "Geist Mono",ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:#7A716A}' +
    '.pf-card .pf-t{font-size:.74rem;line-height:1.3;font-weight:500;letter-spacing:0}';
  var st = document.createElement('style'); st.textContent = css;
  (document.head || document.documentElement).appendChild(st);

  function outside(src) {
    try { return new URL(src, location.href).host !== location.host; } catch (e) { return false; }
  }
  function swap(img) {
    if (!img || !img.src || !outside(img.src)) return;
    if (img.dataset.pf) {   /* already a card: a new photo failed too, so the card describes the new one */
      var c = img.nextSibling; if (c && c.classList && c.classList.contains('pf-card')) { c.setAttribute('aria-label', img.alt || 'Photo'); c.lastChild.textContent = img.alt || c.lastChild.textContent; }
      return;
    }
    img.dataset.pf = '1';
    var d = document.createElement('div');
    d.className = 'pf-card ' + (img.className || '');
    d.setAttribute('role', 'img');
    d.setAttribute('aria-label', img.alt || 'Photo');
    var k = document.createElement('span'); k.className = 'pf-k'; k.textContent = 'Photo';
    var t = document.createElement('span'); t.className = 'pf-t';
    t.textContent = img.alt || 'This photo could not load. Describe what you would expect to see.';
    d.appendChild(k); d.appendChild(t);
    /* the photo stays in the page, hidden: a page may set its src again for the next picture
       (Part 2 Structures does); if that one loads, the photo comes back and the card goes */
    img.style.display = 'none';
    if (img.parentNode) img.parentNode.insertBefore(d, img.nextSibling);
    img.addEventListener('load', function back() {
      if (!img.naturalWidth) return;
      img.removeEventListener('load', back); img.style.display = ''; delete img.dataset.pf;
      if (d.parentNode) d.parentNode.removeChild(d);
    });
  }
  /* a photo that fails from now on */
  window.addEventListener('error', function (e) { var t = e.target; if (t && t.tagName === 'IMG') swap(t); }, true);
  /* a photo that failed before this script ran */
  function scan() {
    var imgs = document.querySelectorAll('img');
    for (var i = 0; i < imgs.length; i++) { var m = imgs[i]; if (m.complete && m.naturalWidth === 0 && m.getAttribute('src')) swap(m); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scan); else scan();
  window.addEventListener('load', scan);
})();

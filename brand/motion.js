/* Prosper Builds / CAAS Studios — SaaS motion kit helpers (pair with brand/motion.css).
   tools/motion.py calls window.onSeek(t) every frame after seeking the CSS animations.

   <h2 data-words data-at="3.6">They leave in</h2>        -> words blur in from 3.6 s, --stagger apart
   <div class="stack" style="--d:8.8s">…</div>              -> children get --i = 0,1,2… automatically
   <span data-count="1500" data-at="13.4" data-dur="1.2" data-prefix="R"></span>   -> counts up 0 → 1,500
   <span data-chars data-at="2" data-gap=".03">Launch</span>                 -> letters cascade in
   <span data-type="Burst pipe in Rondebosch" data-at="9" data-cps="22"></span>     -> types out, with a caret */
(function () {
  const outExpo = k => (k >= 1 ? 1 : 1 - Math.pow(2, -10 * Math.max(k, 0)));
  const num = (el, k, def) => parseFloat(el.dataset[k] ?? def);

  function setup() {
    const stagger = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--stagger')) || 0.08;
    document.querySelectorAll('[data-words]').forEach(el => {
      const at = num(el, 'at', 0);
      let i = 0;
      const walk = node => {
        [...node.childNodes].forEach(c => {
          if (c.nodeType === 3) {
            const frag = document.createDocumentFragment();
            c.textContent.split(/(\s+)/).forEach(part => {
              if (!part) return;
              if (/^\s+$/.test(part)) { frag.append(part); return; }
              const s = document.createElement('span');
              s.className = 'w'; s.textContent = part; s.style.setProperty('--d', (at + i++ * stagger).toFixed(3) + 's');
              frag.append(s);
            });
            c.replaceWith(frag);
          } else if (c.nodeType === 1) walk(c);
        });
      };
      walk(el);
    });
    document.querySelectorAll('[data-chars]').forEach(el => {
      const at = num(el, 'at', 0), gap = num(el, 'gap', 0.03);
      el.innerHTML = [...el.textContent].map((c, i) => c === ' ' ? ' ' :
        `<span class="ch" style="--d:${(at + i * gap).toFixed(3)}s">${c.replace('&', '&amp;').replace('<', '&lt;')}</span>`).join('');
    });
    document.querySelectorAll('.stack, .swap').forEach(st => [...st.children].forEach((c, i) => c.style.setProperty('--i', i)));
    document.querySelectorAll('[data-count]').forEach(el => { el.dataset.fmt = el.dataset.fmt || 'en-US'; });
  }

  window.onSeek = t => {
    document.querySelectorAll('[data-count]').forEach(el => {
      const from = num(el, 'from', 0), to = num(el, 'count', 0), at = num(el, 'at', 0), dur = num(el, 'dur', 1.2);
      const dec = parseInt(el.dataset.dec || '0', 10);
      const v = from + (to - from) * outExpo((t - at) / dur);
      el.textContent = (el.dataset.prefix || '') + v.toLocaleString(el.dataset.fmt, { minimumFractionDigits: dec, maximumFractionDigits: dec }) + (el.dataset.suffix || '');
    });
    document.querySelectorAll('[data-type]').forEach(el => {
      const txt = el.dataset.type, at = num(el, 'at', 0), cps = num(el, 'cps', 20);
      const n = Math.max(0, Math.min(txt.length, Math.floor((t - at) * cps)));
      const caret = t >= at && (n < txt.length || Math.floor(t * 2) % 2 === 0) ? '<i class="caret">|</i>' : '';
      el.innerHTML = txt.slice(0, n).replace(/&/g, '&amp;').replace(/</g, '&lt;') + caret;
    });
    if (window.onSeekExtra) window.onSeekExtra(t);
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', setup); else setup();
})();

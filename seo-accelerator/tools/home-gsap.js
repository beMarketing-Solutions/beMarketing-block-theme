/* Homepage scroll motion (GSAP + ScrollTrigger). Installed 2026-12-15 in the
   bem15-script HTML widget at the bottom of the homepage (page 11360).
   - GSAP is fetched after the page has finished loading, so it does not slow first paint.
   - Not fetched at all for visitors who ask for reduced motion.
   - Hero is left alone. Anything already on screen when GSAP arrives is left alone too,
     so nothing blinks out and back in.
   - If GSAP fails to load, the page shows exactly as it did before. */
(function () {
  if (window.__bemGsap) return; window.__bemGsap = 1;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var V = 'https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/';
  function init() {
    var root = document.querySelector('.elementor-11360');
    if (!root || !window.gsap || !window.ScrollTrigger) return;
    gsap.registerPlugin(ScrollTrigger);
    var all = function (s, ctx) { return gsap.utils.toArray((ctx || root).querySelectorAll(s)); };
    var one = function (s) { return root.querySelector(s); };
    var below = function (el) { return el && el.getBoundingClientRect().top > window.innerHeight * 0.9; };
    function rise(els, trigger, opts) {
      if (!els.length || !below(trigger)) return;
      gsap.from(els, Object.assign({
        y: 28, autoAlpha: 0, duration: 0.7, ease: 'power2.out', stagger: 0.09,
        scrollTrigger: { trigger: trigger, start: 'top 82%', once: true }
      }, opts || {}));
    }
    all('.sectionhead, .connections-head, .difference-clear-head, .trophy-heading, .leadership-heading, .honey-heading')
      .forEach(function (h) { rise([h], h, { y: 20 }); });
    rise(all('[data-case-reveal]'), one('.case-editorial-grid'), { stagger: 0.14 });
    rise(all('.audience-card'), one('.audience-grid'));
    var path = one('.process-line path'), track = one('.process-track');
    if (path && below(track)) {
      var len = parseFloat(path.getAttribute('pathLength')) || path.getTotalLength();
      gsap.fromTo(path, { strokeDasharray: len, strokeDashoffset: len },
        { strokeDashoffset: 0, ease: 'none',
          scrollTrigger: { trigger: track, start: 'top 80%', end: 'bottom 55%', scrub: 0.6 } });
    }
    rise(all('.process-step'), track, { stagger: 0.16 });
    rise(all('.service-panel'), one('.service-panels'), { stagger: 0.12 });
    rise(all('.trophy'), one('.trophy-shelf'), { y: 20, stagger: 0.07 });
    rise(all('.leader'), one('.leadership-grid'), { y: 20, stagger: 0.06 });
    all('.honey-grid').forEach(function (g) { rise(all('.hot-honey-episode', g), g); });
  }
  function load(u, cb) { var s = document.createElement('script'); s.src = u; s.async = true; s.onload = cb; document.head.appendChild(s); }
  function go() { load(V + 'gsap.min.js', function () { load(V + 'ScrollTrigger.min.js', init); }); }
  function start() { if ('requestIdleCallback' in window) requestIdleCallback(go, { timeout: 2500 }); else setTimeout(go, 800); }
  if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
})();

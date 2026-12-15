/* Homepage scroll motion (GSAP + ScrollTrigger). Draft, not installed on the site.
   Needs gsap.min.js and ScrollTrigger.min.js loaded first. Hero is left alone so
   the first paint is unchanged. Does nothing for visitors who ask for reduced motion,
   and nothing at all if GSAP fails to load (content stays visible). */
(function () {
  var root = document.querySelector('.elementor-11360');
  if (!root || !window.gsap || !window.ScrollTrigger) return;
  gsap.registerPlugin(ScrollTrigger);
  var mm = gsap.matchMedia();
  mm.add('(prefers-reduced-motion: no-preference)', function () {
    var all = function (s, ctx) { return gsap.utils.toArray((ctx || root).querySelectorAll(s)); };
    var one = function (s) { return root.querySelector(s); };
    function rise(els, trigger, opts) {
      if (!els.length || !trigger) return;
      gsap.from(els, Object.assign({
        y: 28, autoAlpha: 0, duration: 0.7, ease: 'power2.out', stagger: 0.09,
        scrollTrigger: { trigger: trigger, start: 'top 82%', once: true }
      }, opts || {}));
    }
    // Section headings
    all('.sectionhead, .connections-head, .difference-clear-head, .trophy-heading, .leadership-heading, .honey-heading')
      .forEach(function (h) { rise([h], h, { y: 20 }); });
    // Case studies
    rise(all('[data-case-reveal]'), one('.case-editorial-grid'), { stagger: 0.14 });
    // Who we help
    rise(all('.audience-card'), one('.audience-grid'));
    // Process: line draws as you scroll, steps follow
    var path = one('.process-line path'), track = one('.process-track');
    if (path && track) {
      var pl = parseFloat(path.getAttribute('pathLength'));
      var len = pl || path.getTotalLength();
      gsap.fromTo(path, { strokeDasharray: len, strokeDashoffset: len },
        { strokeDashoffset: 0, ease: 'none',
          scrollTrigger: { trigger: track, start: 'top 80%', end: 'bottom 55%', scrub: 0.6 } });
    }
    rise(all('.process-step'), track, { stagger: 0.16 });
    // Three peaks, awards, leadership, episodes
    rise(all('.service-panel'), one('.service-panels'), { stagger: 0.12 });
    rise(all('.trophy'), one('.trophy-shelf'), { y: 20, stagger: 0.07 });
    rise(all('.leader'), one('.leadership-grid'), { y: 20, stagger: 0.06 });
    all('.honey-grid').forEach(function (g) { rise(all('.hot-honey-episode', g), g); });
  });
})();

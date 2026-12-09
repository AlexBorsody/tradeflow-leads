(() => {
  if (!('IntersectionObserver' in window)) return;
  const illustrations = document.querySelectorAll('.social-inquiry, .desk-thread, .studio-calendar');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  const entrance = new IntersectionObserver(entries => {
    for (const entry of entries) {
      const artwork = entry.target;
      const isInquiry = artwork.classList.contains('social-inquiry');
      if (entry.intersectionRatio >= (isInquiry ? .75 : .35)) {
        artwork.classList.replace('artwork-waiting', 'artwork-entered');
        if (!isInquiry) entrance.unobserve(artwork);
      } else if (isInquiry && !entry.isIntersecting) {
        artwork.classList.replace('artwork-entered', 'artwork-waiting');
      }
    }
  }, {threshold: [0, .35, .75]});

  function configure() {
    entrance.disconnect();
    for (const artwork of illustrations) {
      artwork.classList.remove('artwork-waiting', 'artwork-entered');
      if (!preference.matches) {
        artwork.classList.add('artwork-waiting');
        entrance.observe(artwork);
      }
    }
  }

  configure();
  preference.addEventListener('change', configure);
})();

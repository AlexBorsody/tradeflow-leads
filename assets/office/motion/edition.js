/* Keep artwork readable without JavaScript. Parallax runs only for visible sections,
   once per animation frame, and switches off when reduced motion is requested. */
(() => {
  const scenes = [...document.querySelectorAll('.studio-scene')];
  if (!scenes.length || !('IntersectionObserver' in window)) return;
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  const visible = new Set();
  let frame = 0;
  function paint() {
    frame = 0;
    const height = window.innerHeight;
    const positions = [...visible].map(scene => {
      const rect = scene.getBoundingClientRect();
      return [scene, Math.max(-1, Math.min(1, (height - 2 * rect.top - rect.height) / (height + rect.height)))];
    });
    for (const [scene, position] of positions) {
      scene.style.setProperty('--studio-far', (-12 * position).toFixed(2) + 'px');
      scene.style.setProperty('--studio-near', (36 * position).toFixed(2) + 'px');
      scene.style.setProperty('--studio-turn', (5 * position).toFixed(2) + 'deg');
    }
  }
  function schedule() {
    if (!preference.matches && visible.size && !frame) frame = requestAnimationFrame(paint);
  }
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        visible.add(entry.target);
        entry.target.classList.add('studio-in-view');
      }
      else visible.delete(entry.target);
    }
    schedule();
  });
  function configure() {
    observer.disconnect();
    visible.clear();
    cancelAnimationFrame(frame);
    frame = 0;
    window.removeEventListener('scroll', schedule);
    window.removeEventListener('resize', schedule);
    for (const scene of scenes) {
      for (const property of ['--studio-far','--studio-near','--studio-turn']) scene.style.removeProperty(property);
      if (!preference.matches) observer.observe(scene);
    }
    if (!preference.matches) {
      window.addEventListener('scroll', schedule, {passive:true});
      window.addEventListener('resize', schedule);
    }
  }
  configure();
  preference.addEventListener('change', configure);
})();

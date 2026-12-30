(() => {
  const links = [...document.querySelectorAll('.nav-link')];
  const seen = new IntersectionObserver(list => list.forEach(s => {
    if (s.isIntersecting) links.forEach(a => a.classList.toggle('active', a.hash === '#' + s.target.id));
  }), { rootMargin: '-30% 0px -60% 0px' });
  document.querySelectorAll('main section[id]').forEach(s => seen.observe(s));
  document.getElementById('mailform').addEventListener('submit', e => {
    e.preventDefault();
    const d = new FormData(e.target);
    location.href = 'mailto:kashyapdivyansh2001@gmail.com?subject=' + encodeURIComponent('Portfolio message from ' + d.get('name')) +
      '&body=' + encodeURIComponent(d.get('message') + '\n\nReply to: ' + d.get('email'));
  });
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const face = document.querySelector('.avatar');
  const clamp = v => Math.max(-1, Math.min(1, v));
  let point, waiting = false;
  addEventListener('pointermove', e => {
    point = e;
    if (waiting) return;
    waiting = true;
    requestAnimationFrame(() => {
      waiting = false;
      const r = face.getBoundingClientRect();
      face.style.setProperty('--x', clamp((point.clientX - r.left - r.width / 2) / 300));
      face.style.setProperty('--y', clamp((point.clientY - r.top - r.height / 2) / 300));
    });
  }, { passive: true });
  document.querySelectorAll('.hero-card, .project-card, .shot').forEach(card => {
    card.addEventListener('pointermove', e => {
      if (e.pointerType !== 'mouse') return;
      const r = card.getBoundingClientRect();
      card.style.transform = `perspective(900px) rotateY(${((e.clientX - r.left) / r.width - .5) * 8}deg) rotateX(${(.5 - (e.clientY - r.top) / r.height) * 8}deg)`;
    });
    card.addEventListener('pointerleave', () => card.style.transform = '');
  });
})();

// WhatsApp: todos os botões com data-wa abrem a conversa com uma mensagem pronta.
(function () {
  var phone = '5516999956829';
  var fallback = 'Olá, Miguel! Vim pelo site da V² Vaz Venture e quero conversar sobre um projeto.';
  document.querySelectorAll('[data-wa]').forEach(function (el) {
    var text = el.getAttribute('data-wa-text') || fallback;
    el.href = 'https://wa.me/' + phone + '?text=' + encodeURIComponent(text);
    el.target = '_blank';
    el.rel = 'noopener';
  });

  var year = document.getElementById('ano');
  if (year) year.textContent = new Date().getFullYear();

  // Barra superior ganha fundo ao rolar.
  var bar = document.querySelector('.topbar');
  var onScroll = function () { bar.classList.toggle('is-scrolled', window.scrollY > 12); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Revelação suave das seções (desligada com prefers-reduced-motion).
  var targets = document.querySelectorAll('.section__head, .pillar, .track, .method li, .steps li, .product, .panel');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    targets.forEach(function (el) { el.classList.add('reveal'); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    targets.forEach(function (el) { io.observe(el); });
  }
})();

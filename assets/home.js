/* Home page (v4 design). Shared pieces (theme, language menu, mobile menu,
   rotating word, logo slider, consult dialog, cookie banner) live in main.js. */
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var nav = document.querySelector('.nav');
  addEventListener('scroll', function () { nav.classList.toggle('scrolled', scrollY > 20); }, { passive: true });

  // reveal on scroll
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in-view'); io.unobserve(e.target); } });
  }, { threshold: .15, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal,.track-card').forEach(function (el) { io.observe(el); });

  // highlight the nav link of the section in view
  var links = [].slice.call(document.querySelectorAll('.nav-links a[href^="#"]'));
  var spy = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      links.forEach(function (a) { a.classList.toggle('active', a.getAttribute('href') === '#' + e.target.id); });
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  links.forEach(function (a) { var el = document.querySelector(a.getAttribute('href')); if (el) spy.observe(el); });

  // count-up numbers
  var cio = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      var el = e.target, end = +el.dataset.count, start = end > 1000 ? end - 30 : 0, t0 = null;
      cio.unobserve(el);
      if (reduce) return;
      function step(t) { if (!t0) t0 = t; var p = Math.min((t - t0) / 1400, 1); p = 1 - Math.pow(1 - p, 3); el.textContent = Math.round(start + (end - start) * p); if (p < 1) requestAnimationFrame(step); }
      requestAnimationFrame(step);
    });
  }, { threshold: .6 });
  document.querySelectorAll('[data-count]').forEach(function (el) { cio.observe(el); });

  // hero cards: fan-in, then tilt with the pointer
  var fan = document.getElementById('fan');
  if (fan && !reduce && matchMedia('(min-width: 641px)').matches) {
    fan.classList.add('intro');
    setTimeout(function () {
      fan.querySelectorAll('.fcard').forEach(function (c, i) { c.style.transitionDelay = (i * 70) + 'ms'; });
      fan.classList.remove('intro');
      setTimeout(function () { fan.querySelectorAll('.fcard').forEach(function (c) { c.style.transitionDelay = ''; }); }, 1200);
    }, 250);
    fan.style.transition = 'transform .5s cubic-bezier(.2,.7,.2,1)';
    fan.style.transformStyle = 'preserve-3d';
    fan.addEventListener('mousemove', function (e) {
      var r = fan.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      fan.style.transform = 'rotateY(' + (x * 8) + 'deg) rotateX(' + (-y * 6) + 'deg)';
    });
    fan.addEventListener('mouseleave', function () { fan.style.transform = ''; });
  }

  // case studies carousel buttons
  var cases = document.getElementById('cases');
  document.querySelectorAll('[data-car]').forEach(function (b) {
    b.addEventListener('click', function () {
      var w = cases.querySelector('.case').offsetWidth + 24, rtl = document.dir === 'rtl';
      var dir = b.dataset.car === 'next' ? 1 : -1;
      cases.scrollBy({ left: (rtl ? -w : w) * dir, behavior: reduce ? 'auto' : 'smooth' });
    });
  });

  // inline contact form -> CRM + email (main.js exposes window.mgLead)
  var form = document.getElementById('contactForm');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = form.querySelector('.f-err'), ok = form.querySelector('.ok'), btn = form.querySelector('button[type=submit]');
    var bad = null;
    ['name', 'email', 'company'].forEach(function (n) {
      var f = form[n], v = f.value.trim(), inv = !v || (n === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v));
      f.setAttribute('aria-invalid', inv ? 'true' : 'false'); if (inv && !bad) bad = f;
    });
    if (bad) { err.textContent = form.dataset.req; err.hidden = false; bad.focus(); return; }
    if (form.botcheck.checked) return;
    err.hidden = true;
    var sel = form.querySelector('input[name=need]:checked');
    var data = { name: form.name.value.trim(), email: form.email.value.trim(), company: form.company.value.trim(), phone: form.phone.value.trim(),
      interest: sel ? sel.parentNode.textContent.trim() : '', interest_key: sel ? sel.value : 'both', message: form.message.value.trim(), page: location.href };
    var label = btn.innerHTML; btn.disabled = true; btn.textContent = form.dataset.sending;
    var send = window.mgLead ? window.mgLead(data, form.dataset.subject + ': ' + data.company) : Promise.reject();
    send.then(function () { form.reset(); ok.hidden = false; })
      .catch(function () { err.textContent = form.dataset.err; err.hidden = false; })
      .then(function () { btn.disabled = false; btn.innerHTML = label; });
  });
})();

/* /rebuild campaign page: live figures, amount picker, sticky CTA, sharing and analytics events.
   Figures come from assets/rebuild/campaign.json (updated by hand). Nothing here confirms a payment:
   Ko-fi clicks are tracked as outbound clicks only. No personal data is sent to analytics. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var lang = doc.lang === 'ar' ? 'ar' : 'en';
  var root = document.querySelector('main.rb');
  if (!root) return;

  /* ---------- analytics (GTM dataLayer) ---------- */
  var dl = window.dataLayer = window.dataLayer || [];
  var attr = {};
  try { attr = JSON.parse(sessionStorage.getItem('mg-attr') || 'null') || {}; } catch (e) {}
  function source() {
    if (attr.utm_source) return attr.utm_source;
    if (attr.referrer) { try { return new URL(attr.referrer).hostname; } catch (e) {} }
    return 'direct';
  }
  var base = {
    page_language: lang,
    device_type: window.matchMedia('(max-width: 720px)').matches ? 'mobile' : (window.matchMedia('(max-width: 1024px)').matches ? 'tablet' : 'desktop'),
    traffic_source: source()
  };
  function track(name, params) {
    var o = { event: name };
    for (var k in base) o[k] = base[k];
    if (params) for (var p in params) o[p] = params[p];
    dl.push(o);
  }
  track('campaign_page_view');

  /* ---------- money formatting ---------- */
  function money(n) {
    var s = Number(n).toLocaleString('en-US', { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 });
    return lang === 'ar' ? s + '$' : '$' + s;
  }
  function pct(r, g) {
    var x = r * 100 / g;
    return (x >= 10 || x === 0 ? x.toFixed(0) : x >= 1 ? x.toFixed(1) : x.toFixed(2)) + '%';
  }
  var AR_M = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'];
  var EN_M = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function date(iso) {
    var p = iso.split('-');
    var m = +p[1] - 1, d = +p[2];
    return lang === 'ar' ? d + ' ' + AR_M[m] + ' ' + p[0] : d + ' ' + EN_M[m] + ' ' + p[0];
  }

  /* ---------- live figures from campaign.json ---------- */
  var jsonUrl = (document.querySelector('script[src*="rebuild.js"]') || {}).src;
  if (jsonUrl) {
    jsonUrl = jsonUrl.replace(/rebuild\.js.*$/, 'rebuild/campaign.json');
    fetch(jsonUrl, { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      if (!d || !d.goal) return;
      var raised = Math.max(0, +d.raised || 0), goal = +d.goal;
      var w = Math.min(raised * 100 / goal, 100);
      root.querySelectorAll('[data-p="raised"]').forEach(function (el) { el.textContent = money(raised); });
      root.querySelectorAll('[data-p="left"]').forEach(function (el) { el.textContent = money(Math.max(goal - raised, 0)); });
      root.querySelectorAll('[data-p="pct"]').forEach(function (el) { el.textContent = pct(raised, goal); });
      root.querySelectorAll('[data-p="sup"]').forEach(function (el) { el.textContent = (+d.supporters || 0).toLocaleString('en-US'); });
      root.querySelectorAll('[data-p="bar"]').forEach(function (el) { el.style.setProperty('--w', w.toFixed(3) + '%'); });
      root.querySelectorAll('[role="progressbar"]').forEach(function (el) { el.setAttribute('aria-valuenow', raised); });
      root.querySelectorAll('[data-p="upd"]').forEach(function (el) { if (d.updated) { el.textContent = date(d.updated); el.setAttribute('datetime', d.updated); } });
      markMilestones(w);
    }).catch(function () {});
  }
  function markMilestones(w) {
    root.querySelectorAll('[data-ms]').forEach(function (li) { li.classList.toggle('is-done', w >= +li.getAttribute('data-ms')); });
  }
  var bar0 = root.querySelector('[data-p="bar"]');
  if (bar0) markMilestones(parseFloat(bar0.style.getPropertyValue('--w')) || 0);

  /* ---------- amount picker ---------- */
  var pick = root.querySelector('[data-pick]');
  if (pick) {
    var out = pick.querySelector('[data-impact-out]');
    var echo = pick.querySelector('[data-amt-echo]');
    var custom = pick.querySelector('input[name="custom"]');
    var customRadio = pick.querySelector('input[value="custom"]');
    var go = pick.querySelector('.rb-pick-go');
    var current = 25;
    function setAmount(v, impact) {
      current = v;
      if (out) out.textContent = impact;
      if (echo) echo.textContent = v ? money(v) : (lang === 'ar' ? 'المبلغ الذي اخترته' : 'your amount');
      if (go) go.setAttribute('data-amount', v || '');
    }
    var checked = pick.querySelector('input[name="amt"]:checked');
    if (checked) setAmount(+checked.value, checked.getAttribute('data-impact'));
    pick.addEventListener('change', function (e) {
      var el = e.target;
      if (el.name === 'amt') {
        if (el.value === 'custom') {
          var cv = parseFloat(custom.value);
          setAmount(cv > 0 ? cv : 0, el.getAttribute('data-impact'));
          custom.focus();
        } else {
          setAmount(+el.value, el.getAttribute('data-impact'));
          track('donation_amount_selected', { selected_amount: +el.value, currency: 'USD' });
        }
      } else if (el.name === 'custom') {
        var v = parseFloat(el.value);
        if (v > 0) {
          setAmount(Math.round(v * 100) / 100, customRadio.getAttribute('data-impact'));
          track('custom_amount_entered', { selected_amount: Math.round(v * 100) / 100, currency: 'USD' });
        }
      }
    });
    custom.addEventListener('focus', function () { if (!customRadio.checked) { customRadio.checked = true; customRadio.dispatchEvent(new Event('change', { bubbles: true })); } });
    custom.addEventListener('input', function () { var v = parseFloat(custom.value); setAmount(v > 0 ? Math.round(v * 100) / 100 : 0, customRadio.getAttribute('data-impact')); });
  }

  /* ---------- click tracking ---------- */
  root.addEventListener('click', function (e) {
    var a = e.target.closest('a, button');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var loc = a.getAttribute('data-loc') || '';
    if (a.hasAttribute('data-rb-cta')) {
      var amt = a.getAttribute('data-amount');
      track('donate_button_click', { button_location: loc, selected_amount: amt ? +amt : undefined, currency: 'USD' });
    }
    if (/ko-fi\.com/.test(href)) {
      var amt2 = a.getAttribute('data-amount');
      track('kofi_outbound_click', { button_location: loc, selected_amount: amt2 ? +amt2 : undefined, currency: 'USD' });
    }
    var share = a.getAttribute('data-share');
    if (share) track('campaign_share', { share_platform: share });
    var dc = a.getAttribute('data-consult');
    if (dc === 'sponsor') track('sponsorship_click', { button_location: loc });
    if (dc === 'proposal') track('hire_team_click', { button_location: loc });
    if (a.hasAttribute('data-copy')) {
      var label = a.textContent;
      try {
        navigator.clipboard.writeText(a.getAttribute('data-copy')).then(function () {
          a.textContent = a.getAttribute('data-done');
          setTimeout(function () { a.textContent = label; }, 1800);
        });
      } catch (err) {}
    }
  });

  /* ---------- FAQ ---------- */
  root.querySelectorAll('.rb-faq').forEach(function (d, i) {
    d.addEventListener('toggle', function () { if (d.open) track('faq_interaction', { faq_index: i + 1, faq_question: d.querySelector('summary').textContent.slice(0, 100) }); });
  });

  /* ---------- section views (once each) ---------- */
  if ('IntersectionObserver' in window) {
    var views = { budget: 'funding_breakdown_view', team: 'team_section_view', sustain: 'sustainability_section_view' };
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { track(views[en.target.id]); io.unobserve(en.target); }
      });
    }, { threshold: 0, rootMargin: '0px 0px -40% 0px' });
    Object.keys(views).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }

  /* ---------- scroll depth + sticky CTA ---------- */
  var marks = [50, 75, 90], sent = {};
  var sticky = document.querySelector('[data-sticky]');
  var hero = root.querySelector('.rb-hero');
  var support = document.getElementById('support');
  var footer = document.querySelector('footer');
  function inView(el) { if (!el) return false; var r = el.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; }
  var ticking = false;
  function onScroll() {
    ticking = false;
    var h = document.documentElement.scrollHeight - innerHeight;
    var p = h > 0 ? scrollY * 100 / h : 100;
    marks.forEach(function (m) { if (p >= m && !sent[m]) { sent[m] = 1; track('scroll_' + m); } });
    if (sticky) {
      var past = hero ? hero.getBoundingClientRect().bottom < 0 : scrollY > 600;
      var show = past && !inView(support) && !inView(footer) && !document.querySelector('.consent');
      sticky.hidden = !show;
      doc.classList.toggle('rb-has-sticky', show);
    }
  }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
})();

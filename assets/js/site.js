/* Base Jr — scripts do site (sem dependências)
   Eventos enviados ao dataLayer (GTM/GA4):
   form_start, form_step, form_submit (dispara na /obrigado), whatsapp_click,
   phone_click, email_click, download_material, calculadora_usada, cta_click, consent_update */
(function () {
  'use strict';
  var CFG = window.BJ_CONFIG || {};
  var dl = (window.dataLayer = window.dataLayer || []);
  var qs = function (s, r) { return (r || document).querySelector(s); };
  var qsa = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var PAGE_SERVICE = document.body.getAttribute('data-service') || '';

  // Teste A/B: a primeira página da visita define a variante; o lead na página de obrigado herda a mesma.
  var VARIANTE = (function () {
    var v = document.documentElement.getAttribute('data-variante') || 'a';
    try { var s = sessionStorage.getItem('bj_var'); if (s) return s; sessionStorage.setItem('bj_var', v); } catch (e) {}
    return v;
  })();
  document.querySelectorAll('input[name="variante"]').forEach(function (i) { i.value = VARIANTE; });
  function track(ev, params) {
    var o = { event: ev, page_path: location.pathname };
    if (PAGE_SERVICE) o.page_service = PAGE_SERVICE;
    if (VARIANTE) o.variante = VARIANTE; // teste A/B: a variante da primeira página da sessão
    for (var k in params || {}) if (Object.prototype.hasOwnProperty.call(params, k)) o[k] = params[k];
    dl.push(o);
    if (CFG.debug && window.console) console.log('[dataLayer]', o);
  }
  window.bjTrack = track;

  function store(type) {
    return {
      get: function (k) { try { var v = window[type].getItem(k); return v ? JSON.parse(v) : null; } catch (e) { return null; } },
      set: function (k, v) { try { window[type].setItem(k, JSON.stringify(v)); } catch (e) {} }
    };
  }
  var ss = store('sessionStorage');
  var ls = store('localStorage');

  /* 1. Atribuição (UTM, gclid) — primeira página da sessão */
  var params = new URLSearchParams(location.search);
  var attr = ss.get('bj_attr') || { landing: location.pathname, referrer: document.referrer || '' };
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'gbraid', 'wbraid'].forEach(function (k) {
    var v = params.get(k); if (v) attr[k] = v.slice(0, 150);
  });
  ss.set('bj_attr', attr);

  /* 2. Header com sombra ao rolar */
  var header = qs('.header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  /* 3. Menu mobile */
  var menuBtn = qs('[data-menu-open]'), mnav = qs('#mnav');
  function closeMenu() {
    if (!mnav) return; mnav.classList.remove('is-open'); document.body.classList.remove('no-scroll');
    if (menuBtn) { menuBtn.setAttribute('aria-expanded', 'false'); menuBtn.focus(); }
  }
  if (menuBtn && mnav) {
    menuBtn.addEventListener('click', function () {
      mnav.classList.add('is-open'); document.body.classList.add('no-scroll'); menuBtn.setAttribute('aria-expanded', 'true');
      var f = qs('a,button', mnav); if (f) f.focus();
    });
    qsa('[data-menu-close]', mnav).forEach(function (b) { b.addEventListener('click', closeMenu); });
    qsa('a', mnav).forEach(function (a) { a.addEventListener('click', function () { if (a.hash && a.pathname === location.pathname) closeMenu(); }); });
    document.addEventListener('keydown', function (e) {
      if (!mnav.classList.contains('is-open')) return;
      if (e.key === 'Escape') { closeMenu(); return; }
      if (e.key === 'Tab') { // v8: o foco fica dentro do menu aberto (é um diálogo modal)
        var fs = qsa('a[href],button:not([disabled])', mnav).filter(function (x) { return x.offsetParent !== null; });
        if (!fs.length) return; var a = fs[0], z = fs[fs.length - 1];
        if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
        else if (!mnav.contains(document.activeElement)) { e.preventDefault(); a.focus(); }
      }
    });
  }

  /* 4. Dropdown "Serviços" */
  qsa('[data-dropdown]').forEach(function (dd) {
    var btn = qs('button', dd), panel = qs('.dropdown__panel', dd);
    if (!btn || !panel) return;
    function set(open) { btn.setAttribute('aria-expanded', open ? 'true' : 'false'); panel.classList.toggle('is-open', open); }
    btn.addEventListener('click', function () { set(btn.getAttribute('aria-expanded') !== 'true'); });
    dd.addEventListener('keydown', function (e) { if (e.key === 'Escape') { set(false); btn.focus(); } });
    dd.addEventListener('focusout', function (e) { if (!dd.contains(e.relatedTarget)) set(false); });
    document.addEventListener('click', function (e) { if (!dd.contains(e.target)) set(false); });
  });

  /* 5. Message match: H1 dinâmico por ?v= (apenas variações pré-aprovadas na página) */
  qsa('[data-variants]').forEach(function (el) {
    var v = params.get('v'); if (!v) return;
    try { var map = JSON.parse(el.getAttribute('data-variants')); if (map[v]) el.textContent = map[v]; } catch (e) {}
  });

  /* 6. Rastreamento de cliques */
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var loc = a.getAttribute('data-loc') || (a.closest('[data-loc]') ? a.closest('[data-loc]').getAttribute('data-loc') : 'conteudo');
    if (/wa\.me|api\.whatsapp\.com/.test(href)) track('whatsapp_click', { link_location: loc });
    else if (href.indexOf('tel:') === 0) track('phone_click', { link_location: loc });
    else if (href.indexOf('mailto:') === 0) track('email_click', { link_location: loc });
    if (a.hasAttribute('data-download')) track('download_material', { file_name: a.getAttribute('data-download') });
    if (a.hasAttribute('data-cta')) track('cta_click', { cta_location: a.getAttribute('data-cta') });
  });

  /* 7. Formulários de lead (multi-etapas e simples) */
  function digits(s) { return (s || '').replace(/\D/g, ''); }
  function maskPhone(v) {
    var d = digits(v).slice(0, 11);
    if (d.length <= 2) return d.length ? '(' + d : '';
    if (d.length <= 6) return '(' + d.slice(0, 2) + ') ' + d.slice(2);
    if (d.length <= 10) return '(' + d.slice(0, 2) + ') ' + d.slice(2, 6) + '-' + d.slice(6);
    return '(' + d.slice(0, 2) + ') ' + d.slice(2, 3) + ' ' + d.slice(3, 7) + '-' + d.slice(7);
  }
  function waLink(msg) { return 'https://wa.me/' + (CFG.whatsapp || '') + '?text=' + encodeURIComponent(msg); }

  qsa('[data-lead-form]').forEach(function (form) {
    var formId = form.getAttribute('data-form-id') || 'form';
    var origem = form.getAttribute('data-origem') || 'orcamento';
    var steps = qsa('.fstep', form);
    var multi = steps.length > 1;
    var current = 1, started = false, lastPointer = 0;
    var live = qs('[data-live]', form), errBox = qs('[data-form-error]', form);
    var bar = qs('.progress__bar span', form), barLabel = qs('[data-progress-label]', form);
    var waAlt = qs('[data-wa-form]', form), selBox = qs('[data-selected-box]', form);

    function stepEl(n) { return qs('.fstep[data-step="' + n + '"]', form); }
    function active() { return steps.filter(function (s) { return s.getAttribute('data-skip') !== 'true'; }); }
    function posOf(n) { var p = -1; active().forEach(function (s, i) { if (Number(s.getAttribute('data-step')) === n) p = i; }); return p; }
    function selected(name) { var i = qs('input[name="' + name + '"]:checked', form); return i ? i : null; }
    function selLabel(name) { var i = selected(name); return i ? (i.getAttribute('data-label') || i.value) : ''; }
    function updateWa() {
      if (!waAlt) return;
      var parts = ['Olá! Vim pelo site da Base Jr e quero um orçamento'];
      var s = selLabel('servico'); if (s) parts[0] += ' de ' + s.toLowerCase();
      var extra = [];
      if (selLabel('imovel')) extra.push('imóvel: ' + selLabel('imovel'));
      if (selLabel('area')) extra.push('área: ' + selLabel('area'));
      if (selLabel('prazo')) extra.push('início: ' + selLabel('prazo'));
      waAlt.setAttribute('href', waLink(parts[0] + '.' + (extra.length ? ' (' + extra.join(', ') + ')' : '')));
    }
    // Tipo de imóvel deduzido do serviço (ex.: projeto de casa → Casa): a pergunta é pulada
    function applyImovel() {
      var st = qs('.fstep[data-name="imovel"]', form); if (!st) return;
      var s = selected('servico'), auto = s && s.getAttribute('data-imovel');
      if (auto) { var r = qs('input[name="imovel"][value="' + auto + '"]', form); if (r) r.checked = true; st.setAttribute('data-skip', 'true'); }
      else st.removeAttribute('data-skip');
    }
    function show(n, focus) {
      // v6: troca de pergunta feita pela pessoa ganha uma entrada curta (CSS @starting-style); a direção diz de onde ela vem
      if (focus) { form.setAttribute('data-moved', ''); form.setAttribute('data-dir', posOf(n) < posOf(current) ? 'back' : 'next'); }
      current = n;
      var total = active().length, idx = posOf(n) + 1;
      steps.forEach(function (s) { s.hidden = Number(s.getAttribute('data-step')) !== n; });
      if (bar) bar.style.width = (idx / total * 100) + '%';
      if (barLabel) barLabel.textContent = 'Etapa ' + idx + ' de ' + total;
      if (live) live.textContent = 'Etapa ' + idx + ' de ' + total;
      var lbl = qs('[data-service-label]', form); if (lbl) lbl.textContent = selLabel('servico') || '—';
      if (selBox) selBox.hidden = n === 1 || !selected('servico');
      if (focus) { var st = stepEl(n); var f = st && qs('legend', st); if (f) { f.setAttribute('tabindex', '-1'); f.focus({ preventScroll: false }); } }
      if (n > 1) { var el = stepEl(n); track('form_step', { form_id: formId, step: idx, step_name: el ? el.getAttribute('data-name') : '' }); }
      updateWa();
    }
    function next() { var a = active(), p = posOf(current); if (p > -1 && p < a.length - 1) show(Number(a[p + 1].getAttribute('data-step')), true); }
    function prev() { var a = active(), p = posOf(current); if (p > 0) show(Number(a[p - 1].getAttribute('data-step')), true); }
    function stepValid() {
      var el = stepEl(current);
      if (el && el.hasAttribute('data-auto') && !selected(el.getAttribute('data-name'))) { showError('Escolha uma opção para continuar.'); return false; }
      return true;
    }
    function start() { if (!started) { started = true; track('form_start', { form_id: formId }); } }
    form.addEventListener('focusin', start);
    form.addEventListener('change', function (e) { start(); if (e.target && e.target.name === 'servico') applyImovel(); hideError(); updateWa(); });

    // Serviço pré-selecionado (landing pages): começa na primeira pergunta depois do serviço
    var pre = form.getAttribute('data-preselect');
    if (multi && pre) {
      var r = qs('input[name="servico"][value="' + pre + '"]', form);
      if (r) { r.checked = true; applyImovel(); var a = active(); show(Number((a[1] || a[0]).getAttribute('data-step')), false); }
      else show(1, false);
    } else if (multi) show(1, false);

    // Perguntas de opção avançam sozinhas no toque/clique (teclado usa "Continuar")
    form.addEventListener('pointerdown', function () { lastPointer = Date.now(); });
    qsa('.fstep[data-auto] input[type="radio"]', form).forEach(function (radio) {
      radio.addEventListener('change', function () {
        if (!multi || Date.now() - lastPointer > 900) return;
        var st = radio.closest('.fstep'); if (!st || Number(st.getAttribute('data-step')) !== current) return;
        setTimeout(next, 180);
      });
    });
    qsa('[data-next]', form).forEach(function (b) { b.addEventListener('click', function () { if (!stepValid()) return; hideError(); next(); }); });
    qsa('[data-prev]', form).forEach(function (b) { b.addEventListener('click', function () { hideError(); prev(); }); });
    qsa('[data-goto]', form).forEach(function (b) { b.addEventListener('click', function () { hideError(); show(Number(b.getAttribute('data-goto')), true); }); });

    // Máscara de telefone
    qsa('input[type="tel"]', form).forEach(function (i) { i.addEventListener('input', function () { i.value = maskPhone(i.value); }); });

    function showError(msg) { if (!errBox) return; errBox.innerHTML = ''; errBox.appendChild(document.createTextNode(msg)); errBox.classList.add('is-visible'); }
    function hideError() { if (errBox) errBox.classList.remove('is-visible'); }
    function fieldErr(input, on) {
      if (!input) return;
      input.setAttribute('aria-invalid', on ? 'true' : 'false');
      var err = input.parentNode.querySelector('.field__err'); if (err) err.classList.toggle('is-visible', on);
    }
    function validate() {
      var ok = true, first = null;
      var nome = qs('[name="nome"]', form), tel = qs('[name="whatsapp"]', form), email = qs('[name="email"]', form), cons = qs('[name="consentimento"]', form);
      if (nome) { var b = nome.value.trim().length < 2; fieldErr(nome, b); if (b) { ok = false; first = first || nome; } }
      if (tel) { var n = digits(tel.value).length; var bt = n < 10 || n > 11; fieldErr(tel, bt); if (bt) { ok = false; first = first || tel; } }
      if (email && email.value.trim()) { var be = !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim()); fieldErr(email, be); if (be) { ok = false; first = first || email; } }
      else if (email && email.required) { fieldErr(email, true); ok = false; first = first || email; }
      else fieldErr(email, false);
      var ce = qs('[data-consent-err]', form);
      if (cons) { var bc = !cons.checked; cons.setAttribute('aria-invalid', bc ? 'true' : 'false'); if (ce) { if (!ce.id) ce.id = (formId || 'f') + '-cons-e'; cons.setAttribute('aria-describedby', ce.id); ce.classList.toggle('is-visible', bc); } if (bc) { ok = false; first = first || cons; } }
      if (!ok) { track('form_error', { form_id: formId }); if (first) first.focus(); }
      return ok;
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault(); hideError();
      if (qs('[name="empresa_site"]', form) && qs('[name="empresa_site"]', form).value) return; // honeypot
      if (!validate()) return;
      var data = {};
      new FormData(form).forEach(function (v, k) { if (k !== 'empresa_site') data[k] = typeof v === 'string' ? v.trim().slice(0, 1500) : v; });
      var a = ss.get('bj_attr') || {};
      for (var k in a) if (Object.prototype.hasOwnProperty.call(a, k)) data['attr_' + k] = a[k];
      data.form_id = formId; data.origem = origem; data.variante_botao = document.documentElement.getAttribute('data-btn') || ''; data.pagina = location.pathname; data.enviado_em = new Date().toISOString();
      if (data.servico) data.servico_label = selLabel('servico');
      if (window.BJ_CALC) data.calculo = window.BJ_CALC.resumo;
      form.classList.add('is-sending');
      var lead = { id: String(Date.now()), nome: (data.nome || '').split(' ')[0], servico: data.servico || origem, servico_label: data.servico_label || '', origem: origem, form_id: formId, ts: Date.now(), counted: false, calc: window.BJ_CALC || null };
      send(data).then(function () {
        ss.set('bj_lead', lead);
        location.href = (CFG.base || '') + 'obrigado.html?origem=' + encodeURIComponent(origem) + (lead.servico ? '&servico=' + encodeURIComponent(lead.servico) : '');
      }).catch(function () {
        form.classList.remove('is-sending');
        showError('Não conseguimos enviar agora. Tente de novo em instantes ou fale com a gente pelo WhatsApp: (55) 98100-3212.');
        track('form_send_fail', { form_id: formId });
      });
    });
    updateWa();
  });

  function send(data) {
    var url = CFG.formEndpoint;
    if (!url) { // modo protótipo: nada é enviado
      if (window.console) console.info('[Base Jr] Modo protótipo — configure formEndpoint em BJ_CONFIG. Dados do lead:', data);
      return new Promise(function (res) { setTimeout(res, 500); });
    }
    if (/script\.google\.com/.test(url)) { // Google Apps Script → planilha
      return fetch(url, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(data) });
    }
    return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r; });
  }

  /* 8. Filtros do portfólio */
  var filterWrap = qs('[data-filters]');
  if (filterWrap) {
    var cards = qsa('[data-cat]'), count = qs('[data-filter-count]');
    qsa('button', filterWrap).forEach(function (b) {
      b.addEventListener('click', function () {
        var f = b.getAttribute('data-filter');
        qsa('button', filterWrap).forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        var n = 0;
        cards.forEach(function (c) { var show = f === 'todos' || (' ' + c.getAttribute('data-cat') + ' ').indexOf(' ' + f + ' ') > -1; c.hidden = !show; if (show) n++; });
        if (count) count.textContent = n + (n === 1 ? ' projeto' : ' projetos');
        track('portfolio_filter', { filter: f });
      });
    });
  }

  /* 9. Calculadora CUB-RS */
  var calc = qs('[data-calc]');
  if (calc && CFG.cub) {
    var area = qs('#calc-area', calc), areaN = qs('#calc-area-n', calc), out = qs('[data-calc-out]'), outM2 = qs('[data-calc-m2]'), outPad = qs('[data-calc-padrao]'), outArea = qs('[data-calc-area]');
    var fmt = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', maximumFractionDigits: 0 });
    var fmt2 = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: 2 });
    var nomes = { R1B: 'Baixo (R1-B)', R1N: 'Normal (R1-N)', R1A: 'Alto (R1-A)' };
    var tracked = false, timer = null, touched = false;
    function compute() {
      var p = (qs('input[name="padrao"]:checked', calc) || {}).value || 'R1N';
      var m2 = Math.max(10, Math.min(2000, Number(areaN.value) || 0));
      var cub = CFG.cub[p]; var total = cub * m2;
      out.textContent = fmt.format(total); outM2.textContent = fmt2.format(cub) + '/m²';
      outPad.textContent = nomes[p]; outArea.textContent = m2 + ' m²';
      window.BJ_CALC = { padrao: p, area: m2, cub: cub, total: Math.round(total), resumo: 'Padrão ' + nomes[p] + ', ' + m2 + ' m², CUB-RS ' + CFG.cub.mes + ' ' + fmt2.format(cub) + '/m² → ' + fmt.format(total) };
      if (touched && !tracked) { clearTimeout(timer); timer = setTimeout(function () { tracked = true; track('calculadora_usada', { padrao: p, area_m2: m2, valor_estimado: Math.round(total) }); }, 700); }
    }
    area.addEventListener('input', function () { touched = true; areaN.value = area.value; compute(); });
    areaN.addEventListener('input', function () { touched = true; if (Number(areaN.value) >= 30 && Number(areaN.value) <= 500) area.value = areaN.value; compute(); });
    qsa('input[name="padrao"]', calc).forEach(function (r) { r.addEventListener('change', function () { touched = true; compute(); }); });
    compute();
  }

  /* 10. Página de obrigado */
  var thanks = qs('[data-thanks]');
  if (thanks) {
    var lead = ss.get('bj_lead');
    var origemQ = params.get('origem') || (lead && lead.origem) || 'orcamento';
    if (lead && lead.nome) qsa('[data-lead-nome]').forEach(function (el) { el.textContent = ', ' + lead.nome; });
    if (lead && lead.servico_label) qsa('[data-lead-servico]').forEach(function (el) { el.textContent = lead.servico_label; });
    qsa('[data-show-origem]').forEach(function (el) { el.hidden = el.getAttribute('data-show-origem').split(' ').indexOf(origemQ) === -1; });
    if (lead && lead.calc) { var cs = qs('[data-calc-resumo]'); if (cs) cs.textContent = lead.calc.resumo; }
    if (lead && !lead.counted && Date.now() - lead.ts < 30 * 60 * 1000) {
      track('form_submit', { form_id: lead.form_id, origem: lead.origem, lead_service: lead.servico });
      lead.counted = true; ss.set('bj_lead', lead);
    }
    var waT = qs('[data-wa-thanks]');
    if (waT) waT.setAttribute('href', waLink('Olá! Acabei de pedir um orçamento pelo site da Base Jr' + (lead && lead.servico_label ? ' (' + lead.servico_label + ')' : '') + ' e queria adiantar a conversa.'));
    if (!CFG.formEndpoint) { var pm = qs('[data-proto-msg]'); if (pm) pm.hidden = false; }
  }

  /* 11. Consentimento LGPD (Consent Mode v2) */
  var banner = qs('#consent');
  // Microsoft Clarity: só com ID configurado e depois do aceite (LGPD)
  function loadClarity() {
    var id = CFG.clarity; if (!id || window.clarity) return;
    (function (c, l, a, r, i, t, y) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); }; t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i; y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y); })(window, document, 'clarity', 'script', id);
  }
  if (ls.get('bj_consent') === 'granted') loadClarity();
  function setConsent(granted) {
    ls.set('bj_consent', granted ? 'granted' : 'denied');
    if (granted) loadClarity();
    var v = granted ? 'granted' : 'denied';
    if (typeof window.gtag === 'function') window.gtag('consent', 'update', { ad_storage: v, ad_user_data: v, ad_personalization: v, analytics_storage: v });
    track('consent_update', { consent: v });
    hideBanner();
  }
  function showBanner() {
    if (!banner) return; banner.hidden = false; document.body.classList.add('consent-open');
    document.body.style.setProperty('--consent-h', banner.offsetHeight + 'px');
  }
  function hideBanner() { if (!banner) return; banner.hidden = true; document.body.classList.remove('consent-open'); }
  if (banner) {
    if (!ls.get('bj_consent')) showBanner();
    qs('[data-consent-accept]', banner).addEventListener('click', function () { setConsent(true); });
    qs('[data-consent-reject]', banner).addEventListener('click', function () { setConsent(false); });
    qsa('[data-consent-open]').forEach(function (b) { b.addEventListener('click', showBanner); });
  }

  /* 12. Ano no rodapé */
  qsa('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

/* v2: barra fixa no celular + revelação ao rolar */
(function () {
  'use strict';
  var bar = document.querySelector('[data-mbar]');
  var forms = Array.prototype.slice.call(document.querySelectorAll('[data-lead-form]'));
  var formVisible = false;
  if (bar) {
    if ('IntersectionObserver' in window && forms.length) {
      var seen = new Map();
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { seen.set(e.target, e.isIntersecting); });
        formVisible = Array.from(seen.values()).some(Boolean); update();
      }, { threshold: 0.15 });
      forms.forEach(function (f) { io.observe(f); });
    }
    var update = function () {
      var on = window.scrollY > 520 && !formVisible && !document.body.classList.contains('consent-open');
      bar.classList.toggle('is-on', on); document.body.classList.toggle('mbar-on', on);
      bar.setAttribute('aria-hidden', on ? 'false' : 'true');
      Array.prototype.forEach.call(bar.querySelectorAll('a'), function (a) { a.tabIndex = on ? 0 : -1; });
    };
    window.addEventListener('scroll', update, { passive: true }); update();
  }
  // v7: sem revelação ao rolar (taste-skill e impeccable): só os momentos sorteados se movem com a rolagem
})();

/* v3: antes/depois, calculadora (comparação, composição, próximo passo), área pré-preenchida */
(function () {
  'use strict';
  var CFG = window.BJ_CONFIG || {};
  Array.prototype.forEach.call(document.querySelectorAll('[data-bat]'), function (box) {
    var btns = box.querySelectorAll('[data-bat-btn]');
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-bat-btn');
        Array.prototype.forEach.call(btns, function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        Array.prototype.forEach.call(box.querySelectorAll('[data-bat-pane]'), function (p) { p.hidden = p.getAttribute('data-bat-pane') !== v; });
        if (window.bjTrack) window.bjTrack('antes_depois', { view: v });
      });
    });
  });

  var calc = document.querySelector('[data-calc]');
  if (calc && CFG.cub) {
    var fmt = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', maximumFractionDigits: 0 });
    // proporções do CUB por padrão (Sinduscon-RS, ago/2026): materiais, mão de obra, adm., equipamentos
    var COMP = { R1B: [47.93, 43.79, 7.60, 0.67], R1N: [48.97, 45.69, 5.31, 0.04], R1A: [59.45, 36.79, 3.72, 0.03] };
    var CORES = ['#7FD3EA', '#5FE0B4', '#EAE7E5', '#34697B'], NOMES = ['Materiais', 'Mão de obra', 'Despesas administrativas', 'Equipamentos'];
    var faixa = function (m2) { return m2 <= 70 ? 1 : m2 <= 150 ? 2 : m2 <= 300 ? 3 : 4; };
    var refresh = function () {
      var r = window.BJ_CALC; if (!r) return;
      Array.prototype.forEach.call(document.querySelectorAll('[data-cmp]'), function (row) {
        var k = row.getAttribute('data-cmp'); row.classList.toggle('is-sel', k === r.padrao);
        row.querySelector('[data-cmp-val]').textContent = fmt.format(CFG.cub[k] * r.area);
      });
      var c = COMP[r.padrao], comp = document.querySelector('[data-comp]');
      if (comp && c) {
        comp.innerHTML = c.map(function (v, i) { return '<span style="width:' + v + '%;background:' + CORES[i] + '"></span>'; }).join('');
        var leg = comp.nextElementSibling && comp.nextElementSibling.classList.contains('comp-legend') ? comp.nextElementSibling : null;
        if (!leg) { leg = document.createElement('ul'); leg.className = 'comp-legend'; comp.parentNode.insertBefore(leg, comp.nextSibling); }
        leg.innerHTML = c.map(function (v, i) { return v >= 1 ? '<li><i style="background:' + CORES[i] + '"></i>' + NOMES[i] + ' ' + v.toFixed(0) + '% · ' + fmt.format(r.total * v / 100) + '</li>' : ''; }).join('');
      }
      var cta = document.querySelector('[data-calc-cta]'); if (cta) cta.href = 'projeto-de-casa.html?area=' + faixa(r.area) + '#orcamento';
      var sh = document.querySelector('[data-calc-share]'); if (sh) sh.href = 'https://wa.me/?text=' + encodeURIComponent('Estimativa de custo da obra (calculadora Base Jr): ' + r.resumo + '. Calcule a sua: https://basejr.com.br/calculadora-custo-de-obra');
    };
    calc.addEventListener('input', function () { setTimeout(refresh, 0); });
    calc.addEventListener('change', function () { setTimeout(refresh, 0); });
    setTimeout(refresh, 0);
  }

  // ?area=1..5 marca a faixa de área no formulário (vindo da calculadora)
  var a = Number(new URLSearchParams(location.search).get('area'));
  if (a >= 1 && a <= 5) Array.prototype.forEach.call(document.querySelectorAll('[data-lead-form]'), function (f) {
    var r = f.querySelector('input[name="area"][id$="-ar' + a + '"]'); if (r) r.checked = true;
  });
})();

/* v7: as respostas das perguntas frequentes ficam abertas (sem sanfona) */

/* v8: letreiro de clientes. Corre devagar sozinho; a pessoa pode arrastar ou rolar para o lado.
   Para ao tocar, ao passar o mouse e ao focar; volta 2 s depois. Sem movimento com prefers-reduced-motion. */
(function () {
  var vps = document.querySelectorAll('[data-mq]');
  if (!vps.length) return;
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  Array.prototype.forEach.call(vps, function (vp) {
    var track = vp.querySelector('.mq8__track');
    var pos = 0, last = 0, hold = 0, hover = false, seen = true, dragging = false, startX = 0, startPos = 0, stopped = calm;
    var tg = vp.parentNode.querySelector('[data-mq-toggle]');
    if (tg) {
      var paint = function () { tg.setAttribute('aria-pressed', stopped ? 'true' : 'false'); tg.setAttribute('aria-label', stopped ? 'Continuar o movimento dos logos' : 'Pausar o movimento dos logos'); tg.classList.toggle('is-paused', stopped); };
      paint(); tg.addEventListener('click', function () { stopped = !stopped; paint(); pos = vp.scrollLeft; });
      if (calm) tg.hidden = true; // sem movimento, não há o que pausar
    }
    var half = function () { return track.scrollWidth / 2; };
    var wrap = function () { var h = half(); if (h > 0) { if (vp.scrollLeft >= h) vp.scrollLeft -= h; if (vp.scrollLeft < 1) vp.scrollLeft += h; } };
    var pause = function () { hold = performance.now() + 2000; };
    vp.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') hover = true; });
    vp.addEventListener('pointerleave', function () { hover = false; pause(); });
    vp.addEventListener('touchstart', pause, { passive: true });
    vp.addEventListener('wheel', pause, { passive: true });
    vp.addEventListener('focusin', function () { hover = true; });
    vp.addEventListener('focusout', function () { hover = false; pause(); });
    vp.addEventListener('scroll', function () { wrap(); if (Math.abs(vp.scrollLeft - pos) > 2) pos = vp.scrollLeft; }, { passive: true });
    // arrastar com o mouse (no toque, a rolagem nativa já faz isso)
    vp.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; dragging = true; startX = e.clientX; startPos = vp.scrollLeft; vp.classList.add('is-drag'); vp.setPointerCapture(e.pointerId); });
    vp.addEventListener('pointermove', function (e) { if (!dragging) return; vp.scrollLeft = startPos - (e.clientX - startX); });
    var end = function () { if (!dragging) return; dragging = false; vp.classList.remove('is-drag'); pos = vp.scrollLeft; pause(); };
    vp.addEventListener('pointerup', end); vp.addEventListener('pointercancel', end);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { seen = es[0].isIntersecting; }).observe(vp);
    if (calm) return;
    var step = function (t) {
      var dt = last ? Math.min(t - last, 64) : 0; last = t;
      if (!stopped && seen && !hover && !dragging && t > hold && document.visibilityState === 'visible') {
        pos += dt * 0.03;                 // 30 px por segundo
        var h = half(); if (h > 0 && pos >= h) pos -= h;
        vp.scrollLeft = pos;
      }
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  });
})();

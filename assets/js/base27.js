/* Base Jr. — Interactive, Consent Mode v2 (LGPD), Analytics & Accessible Carousel Engine */
(function () {
  'use strict';

  var CFG = window.BJ_CONFIG || {};
  var dl = (window.dataLayer = window.dataLayer || []);
  var qs = function (s, r) { return (r || document).querySelector(s); };
  var qsa = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var RM = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var urlParams = new URLSearchParams(location.search);

  /* --------------------------------------------------------------------------
     1. LGPD / Basic Consent Mode v2 Estrito (zero tags/eventos antes do aceite)
     -------------------------------------------------------------------------- */
  function readConsent() {
    var raw = null;
    try { raw = localStorage.getItem('bj_consent'); } catch (e) {}
    if (raw === 'granted' || raw === '"granted"') return 'granted';
    if (raw === 'denied' || raw === '"denied"') return 'denied';
    return null;
  }

  var consentGranted = readConsent() === 'granted';
  var tagsLoaded = { gtm: false, clarity: false };

  function loadConsentTags() {
    if (!consentGranted) return;
    if (CFG.gtm && String(CFG.gtm).indexOf('XXXX') === -1 && !tagsLoaded.gtm) {
      tagsLoaded.gtm = true;
      dl.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
      var s = document.createElement('script');
      s.async = true;
      s.src = 'https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(CFG.gtm);
      var first = document.getElementsByTagName('script')[0];
      if (first && first.parentNode) first.parentNode.insertBefore(s, first);
      else document.head.appendChild(s);
    }
    if (CFG.clarity && !tagsLoaded.clarity) {
      tagsLoaded.clarity = true;
      (function (c, l, a, r, i) {
        c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
        var t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + encodeURIComponent(i);
        var y = l.getElementsByTagName(r)[0];
        if (y && y.parentNode) y.parentNode.insertBefore(t, y);
        else l.head.appendChild(t);
      })(window, document, 'clarity', 'script', CFG.clarity);
    }
  }

  function clearMeasurementCookies() {
    try {
      var names = document.cookie ? document.cookie.split(';') : [];
      var host = location.hostname;
      var parts = host.split('.');
      var domains = ['', host];
      if (parts.length >= 2) domains.push('.' + parts.slice(-2).join('.'));
      if (parts.length >= 3) domains.push('.' + parts.slice(-3).join('.'));
      names.forEach(function (pair) {
        var name = pair.split('=')[0].trim();
        if (!/^(_ga|_gid|_gcl_)/i.test(name)) return;
        domains.forEach(function (dom) {
          document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + (dom ? '; domain=' + dom : '');
        });
      });
    } catch (e) {}
  }

  /* --------------------------------------------------------------------------
     2. UTMs de Sessão (Last Non-Direct Click) & Message Match (?v=)
     -------------------------------------------------------------------------- */
  var UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'];

  function cleanParam(val) {
    if (!val) return '';
    return String(val).replace(/[\x00-\x1f\x7f<>]/g, '').replace(/\s+/g, ' ').trim().slice(0, 80);
  }

  function captureUtm() {
    var fresh = {};
    var hasAny = false;
    UTM_KEYS.forEach(function (k) {
      var v = cleanParam(urlParams.get(k));
      if (v) { fresh[k] = v; hasAny = true; }
    });
    if (hasAny) {
      fresh.landing_path = location.pathname;
      fresh.captured_at = new Date().toISOString().slice(0, 19) + 'Z';
      try { sessionStorage.setItem('bj_utm', JSON.stringify(fresh)); } catch (e) {}
      return fresh;
    }
    return readUtm();
  }

  function readUtm() {
    try {
      var raw = sessionStorage.getItem('bj_utm');
      if (raw) {
        var parsed = JSON.parse(raw);
        if (parsed && typeof parsed === 'object') return parsed;
      }
    } catch (e) {}
    return {};
  }

  function utmRefLine() {
    var u = readUtm();
    if (!u.utm_source && !u.utm_campaign) return '';
    var head = [u.utm_source, u.utm_medium].filter(Boolean).join(' / ');
    var camp = u.utm_campaign ? (head ? ' (' + u.utm_campaign + ')' : u.utm_campaign) : '';
    return '• Referência de acesso: ' + head + camp;
  }

  captureUtm();

  var activeVariant = '';
  qsa('[data-variants]').forEach(function (el) {
    var v = urlParams.get('v');
    if (!v) return;
    try {
      var map = JSON.parse(el.getAttribute('data-variants'));
      if (map && Object.prototype.hasOwnProperty.call(map, v) && typeof map[v] === 'string') {
        el.textContent = map[v];
        activeVariant = v;
      }
    } catch (e) {}
  });

  /* --------------------------------------------------------------------------
     3. Camada de Eventos (Strict Consent + Zero PII + Anti-Duplicação)
     -------------------------------------------------------------------------- */
  var lastFired = {};

  function track(ev, params, dedupKey, windowMs) {
    if (!consentGranted) return;
    var key = ev + '|' + (dedupKey || '');
    var now = Date.now();
    var win = typeof windowMs === 'number' ? windowMs : 700;
    if (lastFired[key] && (now - lastFired[key]) < win) return;
    lastFired[key] = now;

    var payload = {
      event: ev,
      page_path: location.pathname,
      page_service: (document.body && document.body.getAttribute('data-service')) || 'institucional'
    };
    if (activeVariant) payload.message_match_variant = activeVariant;

    var u = readUtm();
    UTM_KEYS.forEach(function (k) {
      if (u[k]) payload[k] = u[k];
    });

    if (params && typeof params === 'object') {
      Object.keys(params).forEach(function (k) {
        if (params[k] !== undefined && params[k] !== null) payload[k] = params[k];
      });
    }
    dl.push(payload);
  }
  window.bjTrack = track;

  function waUrl(msg) {
    return 'https://wa.me/' + (CFG.whatsapp || '5555981003212') + '?text=' + encodeURIComponent(msg);
  }

  function readCalc() {
    if (window.BJ_CALC && window.BJ_CALC.resumo) return window.BJ_CALC;
    try {
      var raw = sessionStorage.getItem('bj_calc');
      if (raw) {
        var parsed = JSON.parse(raw);
        if (parsed && parsed.resumo) return parsed;
      }
    } catch (e) {}
    return null;
  }

  function saveCalc(obj) {
    window.BJ_CALC = obj;
    try { sessionStorage.setItem('bj_calc', JSON.stringify(obj)); } catch (e) {}
  }

  /* --------------------------------------------------------------------------
     4. Dispatcher Único Delegado de Cliques (Mutuamente Exclusivo)
     -------------------------------------------------------------------------- */
  function inferLocation(el) {
    if (el.closest('header')) return 'header';
    if (el.closest('#mnav')) return 'mnav';
    if (el.closest('.h27')) return 'hero';
    if (el.closest('.eq27')) return 'closing_cta';
    if (el.closest('footer')) return 'footer';
    return 'page';
  }

  function formTrackingMeta(el) {
    var form = el.closest('[data-brief-form]');
    var sel = form && qs('[name="servico"]', form);
    return {
      form_id: (form && form.id) || 'brief',
      service_selected: (sel && sel.value) || '',
      has_cub_ref: !!(form && form.getAttribute('data-has-cub-ref') === '1')
    };
  }

  document.addEventListener('click', function (e) {
    var target = e.target;
    if (!target || !target.closest) return;

    var hWa = target.closest('[data-handoff-wa]');
    if (hWa) {
      var metaWa = formTrackingMeta(hWa);
      track('form_handoff_whatsapp', metaWa, metaWa.form_id);
      return;
    }

    var hMail = target.closest('[data-handoff-mail]');
    if (hMail) {
      var metaMail = formTrackingMeta(hMail);
      track('form_handoff_email', metaMail, metaMail.form_id);
      return;
    }

    var waEl = target.closest('a[href*="wa.me"], a[href*="api.whatsapp.com"], [data-track="whatsapp"]');
    if (waEl) {
      var href = waEl.getAttribute('href') || '';
      var u = readUtm();
      if (waEl.tagName === 'A' && u.utm_source && u.utm_campaign && /wa\.me|api\.whatsapp\.com/.test(href) && href.indexOf('%5BRef%3A') === -1 && href.indexOf('[Ref:') === -1) {
        try {
          var parsedUrl = new URL(href);
          var txt = parsedUrl.searchParams.get('text') || '';
          if (txt) {
            parsedUrl.searchParams.set('text', txt + ' [Ref: ' + u.utm_source + ' / ' + u.utm_campaign + ']');
            waEl.setAttribute('href', parsedUrl.toString());
          }
        } catch (err) {}
      }
      var loc = waEl.getAttribute('data-track-loc') || inferLocation(waEl);
      track('whatsapp_click', { link_location: loc }, loc);
      return;
    }

    var ctaEl = target.closest('[data-track="cta"]');
    if (ctaEl) {
      var ctaLoc = ctaEl.getAttribute('data-track-loc') || inferLocation(ctaEl);
      var ctaHref = ctaEl.getAttribute('href') || '';
      var ctaLabel = (ctaEl.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60);
      track('cta_click', { cta_location: ctaLoc, cta_target: ctaHref, cta_label: ctaLabel }, ctaLoc + '|' + ctaHref);
    }
  });

  /* --------------------------------------------------------------------------
     5. Tema Claro / Escuro
     -------------------------------------------------------------------------- */
  qsa('[data-tema-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var cur = document.documentElement.getAttribute('data-tema') === 'escuro' ? 'escuro' : 'claro';
      var next = cur === 'escuro' ? 'claro' : 'escuro';
      document.documentElement.setAttribute('data-tema', next);
      try { localStorage.setItem('bj-tema', next); } catch (e) {}
    });
  });

  /* --------------------------------------------------------------------------
     6. Header Transparente sobre Capa h27 → Vidro Fosco
     -------------------------------------------------------------------------- */
  var header = qs('.header');
  var hero = qs('[data-h27]');
  function updHeader() {
    var y = window.scrollY;
    if (header) header.classList.toggle('is-scrolled', y > 10);
    if (hero) {
      var hH = hero.offsetHeight || 600;
      document.documentElement.classList.toggle('hdr27-sobre', y < hH - (header ? header.offsetHeight : 70) - 8);
    }
  }
  if (header || hero) {
    var hTick = false;
    window.addEventListener('scroll', function () {
      if (!hTick) {
        hTick = true;
        requestAnimationFrame(function () { hTick = false; updHeader(); });
      }
    }, { passive: true });
    window.addEventListener('resize', updHeader);
    updHeader();
  }

  /* --------------------------------------------------------------------------
     7. Dropdown Serviços
     -------------------------------------------------------------------------- */
  qsa('[data-dropdown]').forEach(function (dd) {
    var btn = qs('button', dd), panel = qs('.dropdown__panel', dd);
    if (!btn || !panel) return;
    function setOpen(open) {
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      panel.classList.toggle('is-open', open);
    }
    btn.addEventListener('click', function () { setOpen(btn.getAttribute('aria-expanded') !== 'true'); });
    dd.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setOpen(false); btn.focus(); } });
    document.addEventListener('click', function (e) { if (!dd.contains(e.target)) setOpen(false); });
    dd.addEventListener('focusout', function (e) { if (e.relatedTarget && !dd.contains(e.relatedTarget)) setOpen(false); });
  });

  /* --------------------------------------------------------------------------
     8. Menu Mobile com Focus Trap
     -------------------------------------------------------------------------- */
  var menuOpenBtn = qs('[data-menu-open]'), mnav = qs('#mnav');
  function closeMenu() {
    if (!mnav) return;
    mnav.classList.remove('is-open');
    document.body.classList.remove('no-scroll');
    if (menuOpenBtn) { menuOpenBtn.setAttribute('aria-expanded', 'false'); menuOpenBtn.focus(); }
  }
  if (menuOpenBtn && mnav) {
    /* Girou ou alargou a tela: o menu de desktop assume e o painel não pode travar a rolagem */
    window.matchMedia('(min-width: 981px)').addEventListener('change', function (e) {
      if (e.matches && mnav.classList.contains('is-open')) closeMenu();
    });
    menuOpenBtn.addEventListener('click', function () {
      mnav.classList.add('is-open');
      document.body.classList.add('no-scroll');
      menuOpenBtn.setAttribute('aria-expanded', 'true');
      var f = qs('button, a[href]', mnav);
      if (f) f.focus();
    });
    qsa('[data-menu-close]', mnav).forEach(function (b) { b.addEventListener('click', closeMenu); });
    qsa('a', mnav).forEach(function (a) {
      a.addEventListener('click', function () { if (a.hash && a.pathname === location.pathname) closeMenu(); });
    });
    document.addEventListener('keydown', function (e) {
      if (!mnav.classList.contains('is-open')) return;
      if (e.key === 'Escape') { closeMenu(); return; }
      if (e.key === 'Tab') {
        var fs = qsa('a[href], button:not([disabled])', mnav);
        if (!fs.length) return;
        var a = fs[0], z = fs[fs.length - 1];
        if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
      }
    });
  }

  /* --------------------------------------------------------------------------
     9. Letreiro de Clientes: Pausar / Retomar
     -------------------------------------------------------------------------- */
  qsa('[data-mq-toggle]').forEach(function (btn) {
    var vp = btn.closest('.mq8') && qs('.mq8__vp', btn.closest('.mq8'));
    if (!vp) return;
    btn.addEventListener('click', function () {
      var paused = vp.classList.toggle('is-paused');
      btn.setAttribute('aria-pressed', paused ? 'true' : 'false');
      btn.textContent = paused ? 'Retomar' : 'Pausar';
    });
  });

  /* --------------------------------------------------------------------------
     10. Carrossel Circular Manual Infinito de Avaliações (pr29 — sem auto-scroll)
     -------------------------------------------------------------------------- */
  qsa('[data-pr29]').forEach(function (wrap) {
    var vp = qs('.pr29__vp', wrap);
    var trackEl = qs('.pr29__track', wrap);
    var realCards = qsa('.pr29__card', trackEl);
    var dots = qsa('.pr29__pt', wrap);
    var live = qs('[data-pr29-aviso]', wrap);
    var n = realCards.length;
    if (!vp || !trackEl || n < 2) return;

    var PAD = Math.min(3, n); /* clones de cada lado: cobrem telas largas também durante o passo */
    function makeClone(src, logicalIdx) {
      var cl = src.cloneNode(true);
      cl.classList.remove('is-active');
      cl.setAttribute('aria-hidden', 'true');
      cl.setAttribute('data-pr29-clone', '1');
      cl.setAttribute('data-pr29-idx', String(logicalIdx));
      qsa('a, button', cl).forEach(function (el) { el.setAttribute('tabindex', '-1'); });
      return cl;
    }

    var beforeFrag = document.createDocumentFragment();
    for (var b = n - PAD; b < n; b++) beforeFrag.appendChild(makeClone(realCards[b], b));
    trackEl.insertBefore(beforeFrag, trackEl.firstChild);
    for (var f = 0; f < PAD; f++) trackEl.appendChild(makeClone(realCards[f], f));

    var allCards = qsa('.pr29__card', trackEl);
    var pos = PAD; /* começa no 1º card real, com vizinhos reais à esquerda e à direita */
    var logical = 0;
    var snapTimer = null;

    function offsetFor(p) {
      var card = allCards[p];
      if (!card) return 0;
      return -(card.offsetLeft - (vp.clientWidth - card.offsetWidth) / 2);
    }

    function applyClasses(p, logIdx, announce) {
      allCards.forEach(function (c, i) {
        c.classList.toggle('is-active', i === p);
      });
      dots.forEach(function (d, i) {
        var on = i === logIdx;
        d.classList.toggle('is-on', on);
        if (on) d.setAttribute('aria-current', 'true');
        else d.removeAttribute('aria-current');
      });
      if (announce && live) live.textContent = 'Depoimento ' + (logIdx + 1) + ' de ' + n;
    }

    function positionTrack(instant) {
      if (instant || RM) trackEl.classList.add('is-snap');
      else trackEl.classList.remove('is-snap');
      trackEl.style.transform = 'translate3d(' + offsetFor(pos) + 'px, 0, 0)';
      if (instant || RM) {
        void trackEl.offsetWidth;
        trackEl.classList.remove('is-snap');
      }
    }

    function snapIfClone() {
      if (pos < PAD || pos >= PAD + n) {
        clearTimeout(snapTimer);
        pos = PAD + logical;
        applyClasses(pos, logical, false);
        positionTrack(true);
      }
    }

    function moveToPos(nextPos, announce) {
      clearTimeout(snapTimer);
      pos = Math.max(0, Math.min(allCards.length - 1, nextPos));
      logical = ((pos - PAD) % n + n) % n;
      applyClasses(pos, logical, announce);
      positionTrack(false);

      /* Quando entrar na zona de clone, reposiciona silenciosamente para o slot real idêntico */
      if (pos < PAD || pos >= PAD + n) {
        var realPos = PAD + logical;
        snapTimer = setTimeout(function () {
          pos = realPos;
          applyClasses(pos, logical, false);
          positionTrack(true);
        }, RM ? 10 : 380);
      }
    }

    function stepBy(delta, announce) {
      snapIfClone();
      moveToPos(pos + delta, announce);
    }

    qsa('[data-pr29-passo]', wrap).forEach(function (btn) {
      btn.addEventListener('click', function () {
        stepBy(parseInt(btn.getAttribute('data-pr29-passo'), 10), true);
      });
    });

    qsa('[data-pr29-ir]', wrap).forEach(function (btn) {
      btn.addEventListener('click', function () {
        snapIfClone();
        moveToPos(PAD + parseInt(btn.getAttribute('data-pr29-ir'), 10), true);
      });
    });

    allCards.forEach(function (card, idx) {
      card.addEventListener('click', function (e) {
        if (idx === pos) return;
        if (e.target && e.target.closest && e.target.closest('a, button')) return;
        moveToPos(idx, true);
      });
      if (idx >= PAD && idx < PAD + n) {
        card.addEventListener('focusin', function () {
          if (idx !== pos) {
            snapIfClone();
            moveToPos(idx, false);
          }
        });
      }
    });

    wrap.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); stepBy(1, true); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); stepBy(-1, true); }
      else if (e.key === 'Home') { e.preventDefault(); snapIfClone(); moveToPos(PAD, true); }
      else if (e.key === 'End') { e.preventDefault(); snapIfClone(); moveToPos(PAD + n - 1, true); }
    });

    /* Suporte a gesto horizontal em touch */
    var touchX = null;
    vp.addEventListener('touchstart', function (e) {
      if (e.touches && e.touches.length === 1) touchX = e.touches[0].clientX;
    }, { passive: true });
    vp.addEventListener('touchend', function (e) {
      if (touchX === null || !e.changedTouches || !e.changedTouches.length) return;
      var dx = e.changedTouches[0].clientX - touchX;
      touchX = null;
      if (Math.abs(dx) >= 40) stepBy(dx < 0 ? 1 : -1, true);
    }, { passive: true });

    window.addEventListener('resize', function () { positionTrack(true); });
    applyClasses(pos, logical, false);
    positionTrack(true);
  });

  /* --------------------------------------------------------------------------
     10b. Carrossel de Projetos na Home ([data-pf-car]): deriva lenta em laço contínuo
     A rolagem continua nativa (toque, roda, teclado). A cada quadro a parte inteira vai para
     scrollLeft e a fração para transform: o movimento sai liso mesmo a menos de 1px por quadro.
     Sem JS, a faixa segue rolável com a barra nativa.
     -------------------------------------------------------------------------- */
  qsa('[data-pf-car]').forEach(function (wrap) {
    var vp = qs('.pf-car__vp', wrap), faixa = qs('.pf-car__track', wrap);
    var reais = faixa ? qsa('.pf-car__item', faixa) : [];
    if (!vp) return;
    if (reais.length < 4 || !('IntersectionObserver' in window)) { /* sem laço: as setas só rolam a faixa */
      qsa('[data-pf-passo]', wrap).forEach(function (btn) {
        btn.addEventListener('click', function () {
          vp.scrollLeft += parseInt(btn.getAttribute('data-pf-passo'), 10) * vp.clientWidth * 0.6;
        });
      });
      return;
    }
    var marca = qs('[data-pf-barra] i', wrap), btnPausa = qs('[data-pf-pausa]', wrap);
    var VEL = 28; /* px por segundo */

    function copias() {
      var frag = document.createDocumentFragment();
      reais.forEach(function (li) {
        var c = li.cloneNode(true);
        c.setAttribute('aria-hidden', 'true');
        qsa('a', c).forEach(function (a) { a.setAttribute('tabindex', '-1'); });
        qsa('img', c).forEach(function (im) { im.alt = ''; im.decoding = 'sync'; });
        frag.appendChild(c);
      });
      return frag;
    }
    var depois = copias(), primeiraCopia = depois.firstChild;
    faixa.insertBefore(copias(), faixa.firstChild);
    faixa.appendChild(depois);
    wrap.classList.add('is-loop');

    var volta = 0, margem = 0, colunas = [];
    var pos = 0, posto = 0, vel = 0, ultimo = 0, quadroId = 0;
    var tween = null, livreEm = 0, rolouEm = 0;
    var auto = !RM, mouse = false, toque = false, foco = false, itemFoco = false;

    function medir() {
      var fr = volta ? (pos + margem - volta) / volta : 0;
      volta = primeiraCopia.offsetLeft - reais[0].offsetLeft;
      margem = parseFloat(getComputedStyle(vp).scrollPaddingLeft) || 0;
      colunas = [];
      qsa('.pf-car__item', faixa).forEach(function (li) {
        var x = li.offsetLeft - margem;
        if (colunas[colunas.length - 1] !== x) colunas.push(x);
      });
      tween = null;
      pos = volta - margem + fr * volta;
      escrever();
    }
    function escrever() {
      vp.scrollLeft = Math.floor(pos);
      posto = vp.scrollLeft;
      faixa.style.transform = 'translate3d(' + (posto - pos).toFixed(3) + 'px,0,0)';
      indicador();
    }
    function indicador() {
      if (!marca) return;
      /* O marcador sai por um lado enquanto reaparece no outro, já no trecho esmaecido */
      var p = ((pos + margem) / volta + 0.3) % 1;
      marca.style.transform = 'translate3d(' + (p * (100 / 0.18 + 100) - 100).toFixed(2) + '%,0,0)';
    }
    function deslocar(d) { pos += d; if (tween) { tween.de += d; tween.ate += d; } }
    function centralizar() {
      if (pos < volta - margem) deslocar(volta);
      else if (pos >= 2 * volta - margem) deslocar(-volta);
      else return false;
      return true;
    }
    function quadro(t) {
      quadroId = requestAnimationFrame(quadro);
      var dt = Math.min(50, t - (ultimo || t)), antes = pos;
      ultimo = t;
      if (Math.abs(vp.scrollLeft - posto) > 1) { /* a pessoa rolou */
        pos = posto = vp.scrollLeft;
        faixa.style.transform = '';
        tween = null; vel = 0; rolouEm = t; livreEm = t + 2500;
        var longe = pos < volta * 0.2 || pos > volta * 2.2;
        if (longe && !itemFoco && centralizar()) escrever(); else indicador();
        return;
      }
      if (tween) {
        var k = Math.min(1, (t - tween.t0) / 620);
        pos = tween.de + (tween.ate - tween.de) * (1 - Math.pow(1 - k, 3));
        if (k === 1) tween = null;
      } else {
        var alvo = auto && !mouse && !toque && !foco && t > livreEm ? VEL : 0;
        vel += (alvo - vel) * Math.min(1, dt / 240);
        if (!alvo && vel < 0.4) vel = 0;
        pos += vel * dt / 1000;
      }
      if (!toque && !itemFoco && t - rolouEm > 180) centralizar(); /* com um projeto focado, trocar pela cópia esconderia o foco */
      if (pos !== antes) escrever();
    }
    function passo(dir) {
      var base = tween ? tween.ate : pos, alvo = base + dir * vp.clientWidth * 0.6, melhor = null;
      colunas.forEach(function (x) {
        if ((x - base) * dir < 8) return;
        if (melhor === null || Math.abs(x - alvo) < Math.abs(melhor - alvo)) melhor = x;
      });
      if (melhor === null) return;
      vel = 0;
      livreEm = performance.now() + 3200;
      if (RM) { tween = null; pos = melhor; centralizar(); escrever(); return; }
      tween = { de: pos, ate: melhor, t0: performance.now() };
    }

    qsa('[data-pf-passo]', wrap).forEach(function (btn) {
      btn.addEventListener('click', function () { passo(parseInt(btn.getAttribute('data-pf-passo'), 10)); });
    });
    vp.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); passo(1); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); passo(-1); }
    });
    if (btnPausa) {
      var rotulo = function () {
        btnPausa.classList.toggle('is-pausado', !auto);
        btnPausa.setAttribute('aria-label', auto ? 'Pausar movimento' : 'Iniciar movimento');
      };
      btnPausa.hidden = false;
      btnPausa.addEventListener('click', function () { auto = !auto; livreEm = 0; rotulo(); });
      rotulo();
    }
    vp.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') mouse = true; });
    vp.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') mouse = false; });
    vp.addEventListener('touchstart', function () { toque = true; vel = 0; tween = null; }, { passive: true });
    ['touchend', 'touchcancel'].forEach(function (ev) {
      vp.addEventListener(ev, function () { toque = false; livreEm = performance.now() + 2500; }, { passive: true });
    });
    vp.addEventListener('focusin', function (e) {
      foco = !!(e.target.matches && e.target.matches(':focus-visible'));
      var li = foco && e.target.closest('.pf-car__item');
      itemFoco = !!li;
      if (!li) return;
      /* o projeto focado aparece inteiro, sem corte na borda */
      requestAnimationFrame(function () {
        var c = li.getBoundingClientRect(), v = vp.getBoundingClientRect();
        if (c.left >= v.left && c.right <= v.right) return;
        pos = posto = vp.scrollLeft; vel = 0;
        var x = li.offsetLeft - margem;
        if (RM) { pos = x; escrever(); } else tween = { de: pos, ate: x, t0: performance.now() };
      });
    });
    vp.addEventListener('focusout', function () { foco = itemFoco = false; });

    var larg = window.innerWidth;
    window.addEventListener('resize', function () {
      if (window.innerWidth !== larg) { larg = window.innerWidth; medir(); }
    });
    medir();

    var carregou = false;
    new IntersectionObserver(function (en) {
      var vis = en[en.length - 1].isIntersecting;
      if (vis && !quadroId) { ultimo = 0; quadroId = requestAnimationFrame(quadro); }
      else if (!vis && quadroId) { cancelAnimationFrame(quadroId); quadroId = 0; }
      if (vis && !carregou) {
        carregou = true; /* deixa as cópias prontas antes da primeira emenda */
        setTimeout(function () { qsa('img', faixa).forEach(function (im) { im.loading = 'eager'; }); }, 2500);
      }
    }, { rootMargin: '120px 0px' }).observe(vp);
  });

  /* --------------------------------------------------------------------------
     11. Portfólio: Filtros (dedup ativo) + Grade/Lista + Lightbox
     -------------------------------------------------------------------------- */
  var archive = qs('[data-archive]');
  if (archive) {
    var items = qsa('[data-archive-item]', archive);
    var countEl = qs('[data-archive-count]');
    var filterBtns = qsa('[data-filter-btn]');
    var viewBtns = qsa('[data-view-btn]');

    filterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (btn.getAttribute('aria-pressed') === 'true') return;
        var f = btn.getAttribute('data-filter-btn');
        filterBtns.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        var n = 0;
        items.forEach(function (it) {
          var cats = ' ' + (it.getAttribute('data-cat') || '') + ' ';
          var show = f === 'todos' || cats.indexOf(' ' + f + ' ') > -1;
          it.hidden = !show;
          var mz = (it.getAttribute('data-mz-' + f) || '').split('|'); /* posição no mosaico deste filtro */
          if (mz[0]) it.style.setProperty('--ga', mz[0]);
          it.classList.toggle('is-larga', mz[1] === '1');
          if (show) n++;
        });
        if (countEl) countEl.textContent = n + (n === 1 ? ' projeto' : ' projetos');
        track('portfolio_filter', { filter: f, results_count: n }, f, 300);
      });
    });

    viewBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var mode = btn.getAttribute('data-view-btn');
        viewBtns.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        archive.setAttribute('data-view', mode);
      });
    });

    var lb = qs('[data-lightbox]');
    if (lb && typeof lb.showModal === 'function') {
      var lbImg = qs('[data-lb-img]', lb), lbTitle = qs('[data-lb-title]', lb),
          lbMeta = qs('[data-lb-meta]', lb), lbLink = qs('[data-lb-link]', lb), lbClose = qs('[data-lb-close]', lb);
      var lastOpener = null;
      qsa('[data-lb-open]', archive).forEach(function (t) {
        t.addEventListener('click', function () {
          lastOpener = t;
          lbImg.src = t.getAttribute('data-lb-src') || '';
          lbImg.alt = t.getAttribute('data-lb-alt') || '';
          lbTitle.textContent = t.getAttribute('data-lb-title') || '';
          lbMeta.textContent = t.getAttribute('data-lb-meta') || '';
          if (lbLink) lbLink.href = t.getAttribute('data-lb-href') || '#';
          lb.showModal();
        });
      });
      if (lbClose) lbClose.addEventListener('click', function () { lb.close(); });
      lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
      lb.addEventListener('close', function () {
        if (lastOpener && typeof lastOpener.focus === 'function') lastOpener.focus();
        lastOpener = null;
      });
    }
  }

  /* --------------------------------------------------------------------------
     12. Comparador Antes/Depois Arrastável + Botões
     -------------------------------------------------------------------------- */
  qsa('[data-bat]').forEach(function (box) {
    var frame = qs('.bat__frame', box);
    var paneAntes = qs('[data-bat-pane="antes"]', box);
    var line = qs('.bat__line', box);
    var range = qs('.bat__range', box);
    var tagA = qs('.bat__tag--a', box), tagD = qs('.bat__tag--d', box);
    var btns = qsa('[data-ba-preset]', box);
    if (!frame || !paneAntes || !line) return;

    function setPos(v) {
      var clamped = Math.max(0, Math.min(100, v));
      paneAntes.style.clipPath = 'inset(0 ' + (100 - clamped) + '% 0 0)';
      line.style.transform = 'translateX(' + clamped + '%)';
      if (range) range.value = clamped;
      if (tagA) tagA.style.opacity = clamped < 12 ? 0 : 1;
      if (tagD) tagD.style.opacity = clamped > 88 ? 0 : 1;
      btns.forEach(function (b) {
        var target = parseFloat(b.getAttribute('data-ba-preset'));
        b.setAttribute('aria-pressed', Math.abs(clamped - target) < 8 ? 'true' : 'false');
      });
    }
    setPos(50);

    var drag = false;
    function pctAt(e) { var r = frame.getBoundingClientRect(); return ((e.clientX - r.left) / r.width) * 100; }
    frame.addEventListener('pointerdown', function (e) {
      if (e.button !== undefined && e.button !== 0) return;
      drag = true;
      try { frame.setPointerCapture(e.pointerId); } catch (err) {}
      setPos(pctAt(e));
    });
    frame.addEventListener('pointermove', function (e) { if (drag) setPos(pctAt(e)); });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (ev) {
      frame.addEventListener(ev, function () { drag = false; });
    });
    if (range) range.addEventListener('input', function () { setPos(parseFloat(range.value)); });
    btns.forEach(function (b) {
      b.addEventListener('click', function () { setPos(parseFloat(b.getAttribute('data-ba-preset'))); });
    });
  });

  /* --------------------------------------------------------------------------
     13. Calculadora CUB-RS + Continuidade sessionStorage + Debounce 900ms
     -------------------------------------------------------------------------- */
  var calc = qs('[data-cub-calc]');
  if (calc && CFG.cub && CFG.cub.tab) {
    var tipoEl = qs('[data-calc-tipo]', calc), padraoWrap = qs('[data-calc-padrao-wrap]', calc);
    var areaRange = qs('[data-calc-range]', calc), areaInput = qs('[data-calc-area]', calc);
    var outRange = qs('[data-calc-out-range]', calc), outBase = qs('[data-calc-out-base]', calc);
    var outMax = qs('[data-calc-out-max]', calc), outCod = qs('[data-calc-out-cod]', calc);
    var outM2 = qs('[data-calc-out-m2]', calc), outSinapi = qs('[data-calc-out-sinapi]', calc);
    var waCta = qs('[data-calc-wa]', calc);
    var fmt0 = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', maximumFractionDigits: 0 });
    var fmt2 = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: 2 });
    var padroesPorTipo = { 'R1': ['B', 'N', 'A'], 'R8': ['B', 'N', 'A'], 'R16': ['N', 'A'], 'CSL8': ['N'], 'CSL16': ['N'], 'GI': [''] };
    var nomesTipo = { 'R1': 'Casa unifamiliar', 'R8': 'Prédio até 8 pav.', 'R16': 'Prédio 9+ pav.', 'CSL8': 'Comercial até 8 pav.', 'CSL16': 'Comercial 9+ pav.', 'GI': 'Galpão industrial' };
    var nomesPadrao = { 'B': 'Baixo', 'N': 'Normal', 'A': 'Alto', '': 'Padrão único' };
    var calcTimer = null;
    var lastCalcSig = '';

    function updatePadraoOptions() {
      if (!padraoWrap || !tipoEl) return;
      var avail = padroesPorTipo[tipoEl.value] || ['N'];
      var radios = qsa('input[name="calc_padrao"]', padraoWrap), okSel = false;
      radios.forEach(function (r) {
        var ok = avail.indexOf(r.value) > -1;
        r.disabled = !ok;
        r.closest('label').hidden = !ok;
        if (ok && r.checked) okSel = true;
      });
      if (!okSel) {
        var fb = avail.indexOf('N') > -1 ? 'N' : avail[0];
        var t = qs('input[name="calc_padrao"][value="' + fb + '"]', padraoWrap);
        if (t) t.checked = true;
      }
    }

    function compute(fromUser) {
      var tipo = tipoEl ? tipoEl.value : 'R1';
      var avail = padroesPorTipo[tipo] || ['N'];
      var selP = qs('input[name="calc_padrao"]:checked', calc);
      var pad = avail[0] === '' ? '' : (selP && avail.indexOf(selP.value) > -1 ? selP.value : avail[0]);
      var cod = pad ? (tipo + '-' + pad) : tipo;
      var cubVal = CFG.cub.tab[cod] || CFG.cub.R1N;
      var vMap = CFG.cub.var12 || {};
      var pct12 = vMap[cod] || vMap[vMap.padrao] || 9.88;
      var area = Math.max(15, Math.min(5000, Number(areaInput.value) || 100));
      var baseTotal = cubVal * area, maxTotal = baseTotal * (1 + pct12 / 100);
      if (outRange) outRange.textContent = fmt0.format(baseTotal) + ' a ' + fmt0.format(maxTotal);
      if (outBase) outBase.textContent = fmt0.format(baseTotal);
      if (outMax) outMax.textContent = fmt0.format(maxTotal) + ' (+' + String(pct12).replace('.', ',') + '% / 12m)';
      if (outCod) outCod.textContent = cod + ' · ' + nomesTipo[tipo] + (pad ? ' (' + nomesPadrao[pad] + ')' : '');
      if (outM2) outM2.textContent = fmt2.format(cubVal) + ' / m²';
      if (outSinapi && CFG.cub.sinapi) outSinapi.textContent = fmt0.format(CFG.cub.sinapi.valor * area) + ' (' + fmt2.format(CFG.cub.sinapi.valor) + '/m²)';

      var resumo = 'Estimativa CUB-RS (' + CFG.cub.mes + '): ' + nomesTipo[tipo] + ' (' + cod + '), ' + area + ' m² → ' + fmt0.format(baseTotal) + ' a ' + fmt0.format(maxTotal);
      var calcObj = {
        cod: cod,
        area: Math.round(area),
        building_type: tipo,
        finish_level: pad || 'unico',
        estimate_base_brl: Math.round(baseTotal),
        resumo: resumo
      };
      window.BJ_CALC = calcObj;
      if (waCta) waCta.href = waUrl('Olá! Usei a estimativa CUB-RS no site da Base Jr. (' + resumo + ') e quero conversar sobre o projeto.');

      if (fromUser) {
        saveCalc(calcObj);
        clearTimeout(calcTimer);
        calcTimer = setTimeout(function () {
          var sig = cod + '|' + Math.round(area);
          if (sig === lastCalcSig) return;
          lastCalcSig = sig;
          track('calculator_estimate', {
            cub_code: cod,
            building_type: tipo,
            finish_level: pad || 'unico',
            area_m2: Math.round(area),
            estimate_base_brl: Math.round(baseTotal)
          }, sig);
        }, 900);
      }
    }

    if (tipoEl) tipoEl.addEventListener('change', function () { updatePadraoOptions(); compute(true); });
    qsa('input[name="calc_padrao"]', calc).forEach(function (r) { r.addEventListener('change', function () { compute(true); }); });
    if (areaRange) areaRange.addEventListener('input', function () { areaInput.value = areaRange.value; compute(true); });
    if (areaInput) areaInput.addEventListener('input', function () {
      var n = Number(areaInput.value);
      if (areaRange && n >= 20 && n <= 600) areaRange.value = n;
      compute(true);
    });
    updatePadraoOptions();
    compute(false);
  }

  /* --------------------------------------------------------------------------
     14. Formulário Honesto (?servico=, form_start 1x, validação viva, UTM & CUB)
     -------------------------------------------------------------------------- */
  function digits(s) { return (s || '').replace(/\D/g, ''); }
  function maskPhone(v) {
    var d = digits(v);
    if (d.length >= 13 && d.slice(0, 2) === '55') d = d.slice(2); /* colado ou preenchido com +55 */
    d = d.slice(0, 11);
    if (d.length <= 2) return d.length ? '(' + d : '';
    if (d.length <= 6) return '(' + d.slice(0, 2) + ') ' + d.slice(2);
    if (d.length <= 10) return '(' + d.slice(0, 2) + ') ' + d.slice(2, 6) + '-' + d.slice(6);
    return '(' + d.slice(0, 2) + ') ' + d.slice(2, 3) + ' ' + d.slice(3, 7) + '-' + d.slice(7);
  }

  /* DDD sem zero, celular de 11 dígitos começando em 9 e nada de número repetido */
  function validPhone(v) {
    var d = digits(v);
    return /^[1-9][1-9](9\d{8}|[2-9]\d{7})$/.test(d) && !/^(\d)\1+$/.test(d.slice(-8));
  }

  function newId() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    return 'p-' + Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 12);
  }

  /* Envia o pedido. Só resolve quando o destino confirma o registro.
     O Google Apps Script não aceita a pré-checagem de CORS (daí text/plain) e
     responde 200 até em erro (daí conferir o "ok" da resposta). */
  function sendLead(endpoint, pedido) {
    var google = /^https:\/\/script\.google\.com\//.test(endpoint);
    var ctl = window.AbortController ? new AbortController() : null;
    var timer = ctl && setTimeout(function () { ctl.abort(); }, 20000);
    return fetch(endpoint, {
      method: 'POST',
      headers: google ? { 'Content-Type': 'text/plain;charset=utf-8' } : { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(pedido),
      signal: ctl ? ctl.signal : undefined
    }).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.text();
    }).then(function (t) {
      var resp = null;
      try { resp = JSON.parse(t); } catch (e) {}
      if (google ? !(resp && resp.ok === true) : (resp && (resp.ok === false || resp.success === false))) throw new Error('Recusado');
    }).finally(function () { if (timer) clearTimeout(timer); });
  }

  var preselectParam = urlParams.get('servico') || '';
  qsa('[data-brief-form]').forEach(function (form) {
    var alertBox = qs('[data-form-alert]', form), handoff = qs('[data-form-handoff]', form);
    var summaryPre = qs('[data-handoff-summary]', form), waBtn = qs('[data-handoff-wa]', form), mailBtn = qs('[data-handoff-mail]', form);
    var telEl = qs('input[type="tel"]', form);
    var servEl = qs('[name="servico"]', form);
    var formStarted = false, lastContent = '', pedidoId = '';

    if (servEl && preselectParam && !servEl.value) {
      var opts = Array.prototype.slice.call(servEl.options || []);
      for (var oi = 0; oi < opts.length; oi++) {
        if (opts[oi].value === preselectParam) { servEl.value = preselectParam; break; }
      }
    }

    if (telEl) telEl.addEventListener('input', function () { telEl.value = maskPhone(telEl.value); });

    function setErr(el, bad) {
      if (!el) return;
      el.setAttribute('aria-invalid', bad ? 'true' : 'false');
      var m = el.closest('.field') && qs('.field__err', el.closest('.field'));
      if (m) m.classList.toggle('is-visible', bad);
    }

    function validateField(el) {
      if (!el || !el.name) return true;
      if (el.name === 'nome') return el.value.trim().length >= 2;
      if (el.name === 'whatsapp') return validPhone(el.value);
      if (el.name === 'servico') return !!el.value;
      if (el.name === 'consentimento') return !!el.checked;
      return true;
    }

    function onInteract(e) {
      var el = e.target;
      if (!el || !el.name || el.name === 'empresa_site') return;
      if (!formStarted && consentGranted) {
        formStarted = true;
        track('form_start', {
          form_id: form.id || 'brief',
          service_selected: (servEl && servEl.value) || ''
        }, form.id || 'brief');
      }
      if (el.getAttribute('aria-invalid') === 'true' && validateField(el)) {
        setErr(el, false);
      }
    }
    form.addEventListener('input', onInteract);
    form.addEventListener('change', onInteract);

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (alertBox) { alertBox.classList.remove('is-visible'); alertBox.textContent = ''; }
      var hp = qs('[name="empresa_site"]', form);
      if (hp && hp.value) return;

      var nome = qs('[name="nome"]', form), contato = qs('[name="whatsapp"]', form),
          servico = qs('[name="servico"]', form), cidade = qs('[name="cidade"]', form),
          detalhes = qs('[name="detalhes"]', form), cons = qs('[name="consentimento"]', form);
      var ok = true, firstBad = null;
      if (nome) { var b = !validateField(nome); setErr(nome, b); if (b) { ok = false; firstBad = firstBad || nome; } }
      if (contato) { var bt = !validateField(contato); setErr(contato, bt); if (bt) { ok = false; firstBad = firstBad || contato; } }
      if (servico) { var bs = !validateField(servico); setErr(servico, bs); if (bs) { ok = false; firstBad = firstBad || servico; } }
      if (cons) { var bc = !validateField(cons); setErr(cons, bc); if (bc) { ok = false; firstBad = firstBad || cons; } }
      if (!ok) { if (firstBad) firstBad.focus(); return; }

      var servText = servico && servico.options ? servico.options[servico.selectedIndex].text.replace(/\u00ad/g, '') : '';
      var calcData = readCalc();
      var hasCub = !!(calcData && calcData.resumo);
      form.setAttribute('data-has-cub-ref', hasCub ? '1' : '0');

      var lines = [
        'Olá, equipe Base Jr.! Gostaria de conversar sobre um projeto:',
        '• Nome: ' + nome.value.trim(),
        '• WhatsApp/Telefone: ' + contato.value.trim(),
        '• Necessidade: ' + servText
      ];
      if (cidade && cidade.value.trim()) lines.push('• Cidade/Bairro: ' + cidade.value.trim());
      if (detalhes && detalhes.value.trim()) lines.push('• Detalhes: ' + detalhes.value.trim());
      if (hasCub) lines.push('• Referência CUB-RS: ' + calcData.resumo);
      var refLine = utmRefLine();
      if (refLine) lines.push(refLine);
      var msg = lines.join('\n');

      function showHandoff() {
        if (!handoff) return;
        if (summaryPre) summaryPre.textContent = msg;
        if (waBtn) waBtn.href = waUrl(msg);
        if (mailBtn) mailBtn.href = 'mailto:' + (CFG.email || 'contato@basejr.com.br') + '?subject=' + encodeURIComponent('Solicitação — ' + servText) + '&body=' + encodeURIComponent(msg);
        handoff.hidden = false;
      }

      var endpoint = CFG.formEndpoint || '';
      if (!endpoint) {
        showHandoff();
        if (handoff) handoff.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'nearest' });
        return;
      }

      if (form.getAttribute('aria-busy') === 'true') return;
      var btn = qs('button[type="submit"]', form);
      form.setAttribute('aria-busy', 'true');
      if (btn) { btn.disabled = true; btn.classList.add('is-loading'); }
      if (handoff) handoff.hidden = true;

      var u = readUtm(), origem = {};
      UTM_KEYS.forEach(function (k) { if (u[k]) origem[k] = u[k]; });
      if (u.landing_path) origem.pagina_entrada = u.landing_path;
      var consLabel = cons && cons.closest('label');
      var pedido = {
        nome: nome.value.trim(),
        whatsapp: contato.value.trim(),
        servico: servText,
        servico_id: servico ? servico.value : '',
        cidade: cidade ? cidade.value.trim() : '',
        detalhes: detalhes ? detalhes.value.trim() : '',
        estimativa_cub: hasCub ? calcData.resumo : '',
        pagina: location.pathname,
        origem: origem,
        consentimento: { aceito: !!(cons && cons.checked), texto: consLabel ? consLabel.textContent.replace(/\s+/g, ' ').trim() : '' }
      };
      /* Mesmo conteúdo reenviado leva o mesmo ID: o destino descarta a repetição */
      var conteudo = JSON.stringify(pedido);
      if (conteudo !== lastContent) { lastContent = conteudo; pedidoId = newId(); }
      pedido.id = pedidoId;

      sendLead(endpoint, pedido).then(function () {
        var salvo = false;
        try {
          sessionStorage.setItem('bj_form_submitted', JSON.stringify({
            form_id: form.id || 'brief',
            service_selected: (servico && servico.value) || '',
            ts: Date.now(),
            counted: false
          }));
          salvo = true;
        } catch (err) {}
        location.href = (CFG.base || '') + 'obrigado.html' + (salvo ? '' : '#enviado');
      }).catch(function () {
        form.removeAttribute('aria-busy');
        if (btn) { btn.disabled = false; btn.classList.remove('is-loading'); }
        if (alertBox) {
          alertBox.textContent = 'Não conseguimos confirmar o envio. Seus dados continuam aqui: tente de novo ou envie pelo WhatsApp ou e-mail abaixo.';
          alertBox.classList.add('is-visible');
        }
        showHandoff();
      });
    });
  });

  /* --------------------------------------------------------------------------
     15. Página Obrigado ([data-thanks]) — form_submit 1x via sessionStorage
     -------------------------------------------------------------------------- */
  function countSubmit() {
    if (!consentGranted || !qs('[data-thanks]')) return;
    try {
      var sub = JSON.parse(sessionStorage.getItem('bj_form_submitted') || 'null');
      if (!sub || sub.counted || !sub.ts || (Date.now() - sub.ts) >= 15 * 60 * 1000) return;
      track('form_submit', {
        form_id: sub.form_id || 'brief',
        service_selected: sub.service_selected || '',
        event_id: 'sub_' + sub.ts
      }, String(sub.ts));
      sub.counted = true;
      sessionStorage.setItem('bj_form_submitted', JSON.stringify(sub));
    } catch (e) {}
  }
  countSubmit();

  /* --------------------------------------------------------------------------
     16. Banner & Preferências de Cookies (LGPD)
     -------------------------------------------------------------------------- */
  var banner = qs('#consent');
  function setConsent(granted) {
    try { localStorage.setItem('bj_consent', JSON.stringify(granted ? 'granted' : 'denied')); } catch (e) {}
    consentGranted = !!granted;
    var v = granted ? 'granted' : 'denied';
    if (typeof window.gtag === 'function') {
      window.gtag('consent', 'update', {
        ad_storage: v,
        ad_user_data: v,
        ad_personalization: v,
        analytics_storage: v
      });
    }
    if (granted) { loadConsentTags(); countSubmit(); }
    else clearMeasurementCookies();
    if (banner) banner.hidden = true;
  }

  if (consentGranted) loadConsentTags();

  if (banner) {
    if (readConsent() === null) banner.hidden = false;
    var acc = qs('[data-consent-accept]', banner), rej = qs('[data-consent-reject]', banner);
    if (acc) acc.addEventListener('click', function () { setConsent(true); });
    if (rej) rej.addEventListener('click', function () { setConsent(false); });
    qsa('[data-consent-open]').forEach(function (b) {
      b.addEventListener('click', function () {
        banner.hidden = false;
        if (acc) acc.focus();
      });
    });
  }

  /* --------------------------------------------------------------------------
     17. Revelação Progressiva Sutil (Abaixo da Dobra, Zero Bloqueio LCP)
     -------------------------------------------------------------------------- */
  if (!RM && 'IntersectionObserver' in window) {
    var targets = qsa('main > section:not(:first-child) > .w11');
    var pending = [];
    var vh = window.innerHeight || 800;
    targets.forEach(function (el) {
      var rect = el.getBoundingClientRect();
      if (rect.top >= vh * 0.94) {
        el.classList.add('rv');
        pending.push(el);
      }
    });
    if (pending.length) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (!en.isIntersecting) return;
          en.target.classList.add('is-in');
          io.unobserve(en.target);
        });
      }, { threshold: 0.06, rootMargin: '0px 0px -20px 0px' });
      pending.forEach(function (el) { io.observe(el); });
    }
  }

  /* --------------------------------------------------------------------------
     18. Ano no Rodapé
     -------------------------------------------------------------------------- */
  qsa('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

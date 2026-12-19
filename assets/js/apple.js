/* Base Jr — v11 "Luz natural": menu de vidro ao rolar, entradas suaves, fotos que assentam,
   números que contam e estrelas que aparecem. Nada se move com movimento reduzido. */
(function () {
  'use strict';
  var RM = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var IO = 'IntersectionObserver' in window;
  function qsa(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  /* 1. Menu: transparente no topo, vidro fosco depois de rolar */
  var header = document.querySelector('.header');
  if (header) {
    var tick = false;
    var upd = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); tick = false; };
    window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true });
    upd();
  }

  if (RM || !IO) {
    qsa('.qt11, .ph11').forEach(function (el) { el.classList.add('is-in'); });
    return;
  }
  var H = window.innerHeight;
  function abaixo(el) { return el.getBoundingClientRect().top > H * 1.02; }
  function observar(els, cls, opts) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add(cls); io.unobserve(e.target); if (e.target._onIn) e.target._onIn(); } });
    }, opts || { rootMargin: '0px 0px -8% 0px', threshold: 0.1 });
    els.forEach(function (el) { io.observe(el); });
  }

  /* 2. Blocos entram com opacidade e um pequeno deslocamento (só os que estão abaixo da primeira tela) */
  var blocos = [];
  qsa('main .w11 > *, main .container > *, main .wrap > *').forEach(function (el) {
    if (el.closest('[data-ap]') || el.querySelector('form') || el.matches('form') || el.querySelector('.ph11--hero')) return;
    if (abaixo(el)) { el.setAttribute('data-ap', ''); blocos.push(el); }
  });
  observar(blocos, 'ap-in', { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });

  /* 3. Fotografias "assentam" (zoom de 6% para 0) ao aparecer */
  var fotos = qsa('.ph11').filter(function (f) { return abaixo(f) && !f.closest('.h11'); });
  fotos.forEach(function (f) { f.setAttribute('data-settle', ''); });
  observar(fotos, 'is-in', { threshold: 0.15 });

  /* 4. Estrelas dos depoimentos */
  var qts = qsa('.qt11');
  qts.forEach(function (q) { if (!abaixo(q)) q.classList.add('is-in'); });
  observar(qts.filter(function (q) { return !q.classList.contains('is-in'); }), 'is-in', { threshold: 0.4 });

  /* 5. Números contam até o valor (largura reservada: nada pula) */
  var fmt = function (n, sep) { return sep ? n.toLocaleString('pt-BR') : String(n); };
  qsa('[data-count]').forEach(function (el) {
    var alvo = parseInt(el.getAttribute('data-count'), 10), sep = !el.hasAttribute('data-nosep');
    if (isNaN(alvo)) return;
    /* conta a partir de 10, 100, 1000… (mesmo número de dígitos): a largura não muda */
    var ini = Math.pow(10, String(alvo).length - 1); if (ini === alvo) return;
    var conta = function () {
      var t0 = performance.now(), D = alvo > 999 ? 1600 : 1300;
      (function passo(t) {
        var k = Math.min(1, (t - t0) / D), e = 1 - Math.pow(1 - k, 3);
        el.textContent = fmt(Math.round(ini + (alvo - ini) * e), sep);
        if (k < 1) requestAnimationFrame(passo);
      })(t0);
    };
    if (alvo > 1900 && !sep) { /* anos (ex.: 1967): conta só a partir da década */
      var base = alvo - 40;
      conta = function () {
        var t0 = performance.now(), D = 1300;
        (function passo(t) { var k = Math.min(1, (t - t0) / D), e = 1 - Math.pow(1 - k, 3); el.textContent = String(Math.round(base + (alvo - base) * e)); if (k < 1) requestAnimationFrame(passo); })(t0);
      };
    }
    el._onIn = conta;
    observar([el], 'is-in', { threshold: 0.6 });
  });

  /* âncoras (#orcamento): mostra tudo de uma vez para não aparecer em branco */
  function mostrarTudo() { blocos.forEach(function (el) { el.classList.add('ap-in'); }); }
  window.addEventListener('hashchange', mostrarTudo);
  if (location.hash) setTimeout(mostrarTudo, 0);
})();

/* v17 — movimento (Emil Kowalski / Apple): títulos que sobem palavra a palavra, comparador antes/depois
   arrastável (clip-path + range acessível) com dica única de direção. Movimento reduzido: só o essencial. */
(function () {
  'use strict';
  var RM = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function qsa(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  /* 1. (v23) títulos entram inteiros e já legíveis: sem animação palavra a palavra */

  /* 2. Antes/depois: vira um comparador que se arrasta, no mouse, no dedo e no teclado */
  qsa('[data-bat]').forEach(function (box) {
    var fr = box.querySelector('.bat__frame'), pa = box.querySelector('[data-bat-pane="antes"]');
    if (!fr || !pa) return;
    box.classList.add('bat--sl'); pa.hidden = false;
    var line = document.createElement('div'); line.className = 'bat__line'; line.setAttribute('aria-hidden', 'true');
    line.innerHTML = '<span class="bat__bar"></span><span class="bat__knob"><svg viewBox="0 0 24 24"><path d="M9 7l-5 5 5 5M15 7l5 5-5 5"/></svg></span>';
    var tA = document.createElement('span'); tA.className = 'bat__tag bat__tag--a'; tA.textContent = 'Antes'; tA.setAttribute('aria-hidden', 'true');
    var tD = document.createElement('span'); tD.className = 'bat__tag bat__tag--d'; tD.textContent = 'Projeto 3D'; tD.setAttribute('aria-hidden', 'true');
    var r = document.createElement('input'); r.type = 'range'; r.min = '0'; r.max = '100'; r.step = '0.5'; r.value = '50'; r.className = 'bat__range';
    r.setAttribute('aria-label', 'Comparar a foto de antes com o projeto 3D. Use as setas para os lados.');
    fr.appendChild(line); fr.appendChild(tA); fr.appendChild(tD); fr.appendChild(r);
    var mexeu = false;
    function set(v) { pa.style.clipPath = 'inset(0 ' + (100 - v) + '% 0 0)'; line.style.transform = 'translateX(' + v + '%)'; tA.style.opacity = v < 14 ? 0 : 1; tD.style.opacity = v > 86 ? 0 : 1; }
    set(50);
    r.addEventListener('input', function () { mexeu = true; set(parseFloat(r.value)); });
    /* arrastar: Pointer Events + captura, a linha segue o dedo 1:1 a partir de onde foi tocado */
    var drag = false;
    function at(e) { var b = fr.getBoundingClientRect(); return Math.max(0, Math.min(100, (e.clientX - b.left) / b.width * 100)); }
    fr.addEventListener('pointerdown', function (e) {
      if (e.button !== undefined && e.button !== 0) return;
      if (e.pointerType === 'mouse') e.preventDefault();
      drag = true; mexeu = true; box.classList.add('is-drag');
      try { fr.setPointerCapture(e.pointerId); } catch (x) {}
      var v = at(e); r.value = v; set(v);
    });
    fr.addEventListener('pointermove', function (e) { if (!drag) return; var v = at(e); r.value = v; set(v); });
    function fim() { drag = false; box.classList.remove('is-drag'); }
    fr.addEventListener('dragstart', function (e) { e.preventDefault(); });
    fr.addEventListener('pointerup', fim); fr.addEventListener('pointercancel', fim); fr.addEventListener('lostpointercapture', fim);
    /* dica única: a linha "respira" para a direita e volta, mostrando que dá para arrastar */
    if (!RM && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (!e.isIntersecting) return; io.disconnect();
          setTimeout(function () {
            if (mexeu) return;
            var t0 = performance.now(), D = 1100;
            (function f(t) {
              if (mexeu) return;
              var k = Math.min(1, (t - t0) / D), s = Math.sin(k * Math.PI), e2 = 1 - Math.pow(1 - s, 3);
              var v = 50 + 14 * e2; r.value = v; set(v);
              if (k < 1) requestAnimationFrame(f); else { r.value = 50; set(50); }
            })(t0);
          }, 450);
        });
      }, { threshold: 0.6 });
      io.observe(fr);
    }
  });
})();

/* v24 — movimento de volta e mais vivo (Emil Kowalski / Apple / taste):
   títulos palavra a palavra, blocos que sobem em cascata, contador nos números, capa com paralaxe leve,
   luz que segue o cursor nos painéis escuros e troca de tema com círculo que se abre do botão.
   Tudo em transform/opacity; com "reduzir movimento" fica parado e legível. */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function qsa(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }

  /* tema claro / escuro */
  var btn = d.querySelector('[data-tema-toggle]');
  function tema() { return root.getAttribute('data-tema') === 'escuro' ? 'escuro' : 'claro'; }
  function marca() { if (btn) btn.setAttribute('aria-pressed', tema() === 'escuro' ? 'true' : 'false'); }
  marca();
  if (btn) btn.addEventListener('click', function (e) {
    var novo = tema() === 'escuro' ? 'claro' : 'escuro';
    function aplica() { root.setAttribute('data-tema', novo); try { localStorage.setItem('bj-tema', novo); } catch (err) {} marca(); }
    if (RM || !d.startViewTransition) { aplica(); return; }
    var r = btn.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    var raio = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    root.classList.add('vt-tema');
    var vt = d.startViewTransition(aplica);
    vt.finished.then(function () { root.classList.remove('vt-tema'); }, function () { root.classList.remove('vt-tema'); });
    vt.ready.then(function () {
      root.animate({ clipPath: ['circle(0px at ' + x + 'px ' + y + 'px)', 'circle(' + raio + 'px at ' + x + 'px ' + y + 'px)'] },
        { duration: 560, easing: 'cubic-bezier(.23,1,.32,1)', pseudoElement: '::view-transition-new(root)' });
    }).catch(function () {});
  });
  try { matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function (e) {
    var salvo; try { salvo = localStorage.getItem('bj-tema'); } catch (err) {}
    if (!salvo) { root.setAttribute('data-tema', e.matches ? 'escuro' : 'claro'); marca(); }
  }); } catch (err) {}

  if (RM || !('IntersectionObserver' in window)) return;
  root.classList.add('mv24');

  /* 1. títulos de seção: palavra a palavra (só os que estão abaixo da primeira tela) */
  var H = innerHeight;
  qsa('main .hd11 h2, main .pq11__t h2, main .or11 h2, main .fn11 h2, main .ms12 h2, main .fq11 h2, main .fq11 h3').forEach(function (h) {
    if (h.getBoundingClientRect().top < H || h.classList.contains('sr-only')) return;
    var i = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(d.createTextNode(p)); return; }
            var s = d.createElement('span'); s.className = 'w17'; s.style.setProperty('--i', Math.min(i++, 9)); s.textContent = p; frag.appendChild(s);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1) walk(n);
      });
    })(h);
    h.classList.add('t17');
  });

  /* 2. blocos em cascata */
  var SD = window.CSS && CSS.supports && CSS.supports('animation-timeline: view()');
  var grupos = SD ? ['.fq11 details', '.cs11', '.pq11__list > div', '.hs11__list > *', '.tr11', '.pr23__sig', '.pg11 > *', '.pf11__grid > *', '.sb16 > li'] :
               ['.ar11s > .ar11', '.pj11 > .pj11__i', '.nm11__list > .nm11__i', '.et11 > li', '.fq11 details', '.qt11', '.or11__form',
                '.cs11', '.pq11__list > div', '.hs11__list > *', '.tr11', '.pr23__sig', '.pg11 > *', '.pf11__grid > *', '.sb16 > li'];
  qsa(grupos.join(',')).forEach(function (el) {
    if (el.getBoundingClientRect().top < H * .9) return;
    var irmaos = Array.prototype.filter.call(el.parentNode.children, function (c) { return c.matches(grupos.join(',')); });
    el.classList.add('rv24'); el.style.setProperty('--rv', Math.min(irmaos.indexOf(el), 6));
  });
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add(e.target.classList.contains('t17') ? 't17-in' : 'rv24-in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  qsa('.rv24, .t17').forEach(function (el) { io.observe(el); });
  /* rede de segurança: o que já passou pela tela nunca fica escondido */
  var pend = false;
  addEventListener('scroll', function () {
    if (pend) return; pend = true;
    setTimeout(function () { pend = false;
      qsa('.rv24:not(.rv24-in), .t17:not(.t17-in)').forEach(function (el) { if (el.getBoundingClientRect().top < innerHeight) el.classList.add(el.classList.contains('t17') ? 't17-in' : 'rv24-in'); });
    }, 250);
  }, { passive: true });

  /* 3. contadores: já existem no bloco v11 ([data-count]) */

  /* 4. capa: paralaxe leve na foto (no máximo 40px) */
  var capa = (window.CSS && CSS.supports && CSS.supports('animation-timeline: view()')) ? null : d.querySelector('.ph11--hero img, .ph11--capa img');
  if (capa) {
    var tick = false;
    addEventListener('scroll', function () {
      if (tick) return; tick = true;
      requestAnimationFrame(function () { var y = Math.min(scrollY, 600); capa.style.transform = 'translate3d(0,' + (y * .07).toFixed(1) + 'px,0) scale(1.06)'; tick = false; });
    }, { passive: true });
  }

  /* 5. luz que segue o cursor nos painéis escuros (só com mouse) */
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    qsa('.fn11, .mj11, footer.closing').forEach(function (el) {
      var s = d.createElement('span'); s.className = 'spot17'; s.setAttribute('aria-hidden', 'true'); el.insertBefore(s, el.firstChild);
      var tx = 0, ty = 0, x = 0, y = 0, raf = 0, ativo = false;
      function passo() { x += (tx - x) * .14; y += (ty - y) * .14; s.style.transform = 'translate3d(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px,0)';
        raf = (Math.abs(tx - x) > .3 || Math.abs(ty - y) > .3) ? requestAnimationFrame(passo) : 0; }
      el.addEventListener('pointermove', function (e) { var b = el.getBoundingClientRect(); tx = e.clientX - b.left; ty = e.clientY - b.top;
        if (!ativo) { ativo = true; x = tx; y = ty; el.classList.add('is-lit'); } if (!raf) raf = requestAnimationFrame(passo); });
      el.addEventListener('pointerleave', function () { ativo = false; el.classList.remove('is-lit'); });
    });
  }
})();

/* v26 — fluidez: cabeçalho que some ao descer, inclinação 3D com interpolação, paralaxe da capa só onde o CSS não faz */
(function () {
  'use strict';
  var d = document, RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var SD = window.CSS && CSS.supports && CSS.supports('animation-timeline: view()');
  if (SD) { /* o CSS já faz a paralaxe da capa: desliga a versão em JS */
    var capa = d.querySelector('.ph11--hero img, .ph11--capa img'); if (capa) capa.style.transform = '';
    window.__bjSemParalaxeJS = true;
  }
  /* cabeçalho */
  var hdr = d.querySelector('.ap .header');
  /* v27: o cabeçalho fica sempre à vista, com o botão de orçamento */
  if (hdr && !RM && !d.querySelector('.fab27')) {
    var ult = scrollY, tick = false;
    addEventListener('scroll', function () {
      if (tick) return; tick = true;
      requestAnimationFrame(function () {
        var y = scrollY, desce = y > ult + 4, sobe = y < ult - 4;
        var aberto = d.querySelector('.mnav.is-open, [data-menu].is-open, .dropdown.is-open');
        if (desce && y > 140 && !aberto) hdr.classList.add('hdr-off'); else if (sobe || y < 80) hdr.classList.remove('hdr-off');
        ult = y; tick = false;
      });
    }, { passive: true });
    d.addEventListener('focusin', function (e) { if (hdr.contains(e.target)) hdr.classList.remove('hdr-off'); });
  }
  /* inclinação 3D */
  if (RM || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  Array.prototype.forEach.call(d.querySelectorAll('.ar11s--2 .ar11__media .ph11, .pj11__i .ph11'), function (el) {
    el.classList.add('tl26');
    var tx = 0, ty = 0, x = 0, y = 0, raf = 0;
    function passo() {
      x += (tx - x) * .18; y += (ty - y) * .18;
      el.style.setProperty('--rx', y.toFixed(2) + 'deg'); el.style.setProperty('--ry', x.toFixed(2) + 'deg');
      raf = (Math.abs(tx - x) > .02 || Math.abs(ty - y) > .02) ? requestAnimationFrame(passo) : 0;
    }
    el.addEventListener('pointermove', function (e) {
      var b = el.getBoundingClientRect(); tx = ((e.clientX - b.left) / b.width - .5) * 3.6; ty = -((e.clientY - b.top) / b.height - .5) * 3;
      el.classList.add('is-tilt'); if (!raf) raf = requestAnimationFrame(passo);
    });
    el.addEventListener('pointerleave', function () { el.classList.remove('is-tilt'); tx = 0; ty = 0; if (!raf) raf = requestAnimationFrame(passo); });
  });
})();

/* v27 — capa cinematográfica (paralaxe leve, cabeçalho transparente sobre a capa) e simulador CUB-RS */
(function () {
  'use strict';
  var d = document, H = d.documentElement;
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hero = d.querySelector('[data-h27]'), hdr = d.querySelector('.ap .header'), tick = false;
  function quadro() {
    tick = false;
    if (!hero) return;
    var y = scrollY, hH = hero.offsetHeight;
    if (!RM) hero.style.setProperty('--h27p', Math.min(1, Math.max(0, y / hH)).toFixed(4));
    /* o botão de orçamento do cabeçalho só aparece depois da capa */
    H.classList.toggle('hdr27-sobre', y < hH - (hdr ? hdr.offsetHeight : 72) - 8);
  }
  function pedir() { if (!tick) { tick = true; requestAnimationFrame(quadro); } }
  if (hero) { quadro(); addEventListener('scroll', pedir, { passive: true }); addEventListener('resize', pedir); }

  /* ---------- simulador ---------- */
  var BRL0 = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', maximumFractionDigits: 0 });
  var BRL2 = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: 2, maximumFractionDigits: 2 });
  var INT = new Intl.NumberFormat('pt-BR', { maximumFractionDigits: 0 });
  var PCT = new Intl.NumberFormat('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  function curto(v) { return v >= 1e6 ? 'R$ ' + new Intl.NumberFormat('pt-BR', { maximumFractionDigits: 1 }).format(v / 1e6) + ' mi' : 'R$ ' + INT.format(Math.round(v / 1e3)) + ' mil'; }
  var TIPOS = {
    casa: { nome: 'Casa térrea', area: [30, 500, 100], pav: null },
    sobrado: { nome: 'Sobrado', area: [60, 600, 160], pav: [2, 3, 2] },
    predio: { nome: 'Edifício residencial', area: [300, 10000, 1500], pav: [2, 40, 6] },
    comercial: { nome: 'Salas e lojas', area: [100, 10000, 800], pav: [1, 40, 4] },
    galpao: { nome: 'Galpão', area: [100, 5000, 600], pav: null }
  };
  var PAD = { B: 'Baixo', N: 'Normal', A: 'Alto', S: 'Superior' };
  function familia(tipo, p) {
    if (tipo === 'casa' || tipo === 'sobrado') return { pre: 'R1', pads: ['B', 'N', 'A'] };
    if (tipo === 'predio') return p >= 9 ? { pre: 'R16', pads: ['N', 'A'] } : { pre: 'R8', pads: ['B', 'N', 'A'] };
    if (tipo === 'comercial') return { pre: p >= 9 ? 'CSL16' : 'CSL8', pads: ['N'] };
    return { pre: 'GI', pads: ['N'] };
  }
  function cod(f, pad) { return f.pre === 'GI' ? 'GI' : f.pre + '-' + pad; }

  Array.prototype.forEach.call(d.querySelectorAll('[data-c27]'), function (root) {
    var D; try { D = JSON.parse(root.querySelector('[data-c27-dados]').textContent); } catch (e) { return; }
    function q(s) { return root.querySelector(s); }
    function qa(s) { return Array.prototype.slice.call(root.querySelectorAll(s)); }
    var form = q('[data-c27-form]'), passos = qa('.c27__p'), prog = qa('.c27__prog li'), etapa = q('[data-c27-etapa]');
    var ir = q('[data-c27-ir]'), volta = q('[data-c27-voltar]'), R = q('[data-c27-r]');
    var area = form.elements.area, range = q('[data-c27-range]'), pav = form.elements.pav, pavCampo = q('[data-c27-pavcampo]'), pavNota = q('[data-c27-pavnota]'), aviso = q('[data-c27-aviso]');
    var n = 1, tocada = false, irTxt = ir.innerHTML;
    function val(nm) { var e = form.querySelector('[name="' + nm + '"]:checked'); return e ? e.value : null; }
    function tipo() { return val('tipo') || 'casa'; }
    function nPav() { var t = TIPOS[tipo()]; if (!t.pav) return 1; var v = parseInt(pav.value, 10); if (isNaN(v)) v = t.pav[2]; return Math.max(t.pav[0], Math.min(t.pav[1], v)); }
    function nArea() { var v = parseFloat(String(area.value).replace(',', '.')); if (isNaN(v)) v = TIPOS[tipo()].area[2]; return Math.max(20, Math.min(50000, Math.round(v))); }
    function ajustaTipo() {
      var t = TIPOS[tipo()];
      range.min = t.area[0]; range.max = t.area[1];
      if (!tocada) { area.value = t.area[2]; }
      range.value = Math.max(t.area[0], Math.min(t.area[1], nArea()));
      pavCampo.hidden = !t.pav;
      if (t.pav) {
        pav.min = t.pav[0]; pav.max = t.pav[1];
        var p = parseInt(pav.value, 10); if (isNaN(p) || p < t.pav[0] || p > t.pav[1]) pav.value = t.pav[2];
        pavNota.textContent = tipo() === 'sobrado' ? 'Dois ou três pavimentos.' : (tipo() === 'predio' ? 'Até 8 pavimentos a conta usa o CUB R8; com 9 ou mais, o R16.' : 'Até 8 pavimentos a conta usa o CUB CSL-8; com 9 ou mais, o CSL-16.');
      }
    }
    function ajustaPadrao() {
      var f = familia(tipo(), nPav()), temA = f.pads.indexOf('A') > -1, ok = { B: f.pads.indexOf('B') > -1, N: true, A: temA, S: temA };
      form.querySelectorAll('[name="padrao"]').forEach(function (r) { r.disabled = !ok[r.value]; });
      var atual = val('padrao'); if (!atual || !ok[atual]) form.querySelector('[name="padrao"][value="N"]').checked = true;
      var t = tipo(), msg = '';
      if (t === 'galpao') msg = 'O CUB de galpão industrial (GI) tem um padrão único.';
      else if (t === 'comercial') msg = 'Para salas e lojas, esta tabela usa o padrão normal.';
      else if (t === 'predio' && nPav() >= 9) msg = 'Com 9 ou mais pavimentos, o CUB (R16) tem só os padrões normal e alto.';
      if (val('padrao') === 'S') msg = (msg ? msg + ' ' : '') + 'O CUB não tem padrão superior: o resultado usa o alto como valor mínimo.';
      aviso.textContent = msg; aviso.hidden = !msg;
    }
    function vai(k, voltando) {
      var de = passos[n - 1], para = passos[k - 1];
      de.hidden = true; de.classList.remove('is-on', 'is-in', 'is-volta');
      para.hidden = false; para.classList.add('is-on');
      if (!RM) { para.classList.remove('is-in'); void para.offsetWidth; para.classList.add('is-in'); para.classList.toggle('is-volta', !!voltando); }
      n = k;
      prog.forEach(function (li, i) { li.classList.toggle('is-on', i < k); });
      etapa.textContent = 'Etapa ' + k + ' de 4';
      volta.hidden = k === 1;
      ir.innerHTML = k === 4 ? 'Ver estimativa ' + (ir.querySelector('svg') ? ir.querySelector('svg').outerHTML : '') : irTxt;
      if (k === 3) ajustaPadrao();
      var lg = para.querySelector('legend'); if (lg) lg.focus({ preventScroll: true });
      visivel();
    }
    function visivel() {
      var top = root.getBoundingClientRect().top, lim = (hdr ? hdr.offsetHeight : 72) + 12;
      if (top < lim) scrollTo({ top: scrollY + top - lim, behavior: RM ? 'auto' : 'smooth' });
    }
    form.addEventListener('change', function (e) {
      if (e.target.name === 'tipo') ajustaTipo();
      if (e.target.name === 'padrao') ajustaPadrao();
    });
    area.addEventListener('input', function () { tocada = true; var v = nArea(); range.value = Math.max(+range.min, Math.min(+range.max, v)); });
    area.addEventListener('blur', function () { area.value = nArea(); });
    range.addEventListener('input', function () { tocada = true; area.value = range.value; });
    pav.addEventListener('blur', function () { pav.value = nPav(); });
    qa('[data-pav]').forEach(function (b) { b.addEventListener('click', function () { pav.value = Math.max(+pav.min, Math.min(+pav.max, nPav() + parseInt(b.getAttribute('data-pav'), 10))); }); });
    form.addEventListener('submit', function (e) { e.preventDefault(); if (n < 4) vai(n + 1); else calcula(); });
    volta.addEventListener('click', function () { if (n > 1) vai(n - 1, true); });
    form.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.type !== 'submit' && e.target.tagName !== 'BUTTON') { e.preventDefault(); if (n < 4) vai(n + 1); else calcula(); } });

    function o(k) { return R.querySelector('[data-o="' + k + '"]'); }
    function conta(el, alvo) {
      if (RM) { el.textContent = BRL0.format(alvo); return; }
      var t0 = performance.now(), dur = 700;
      (function f(t) { var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3); el.textContent = BRL0.format(Math.round(alvo * e)); if (p < 1) requestAnimationFrame(f); })(t0);
    }
    function calcula() {
      var t = tipo(), a = nArea(), p = nPav(), pad = val('padrao') || 'N', f = familia(t, p), efet = pad === 'S' ? 'A' : pad;
      if (f.pads.indexOf(efet) < 0) efet = 'N';
      var c = cod(f, efet), cub = D.tab[c], total = a * cub;
      var temVar = D.var12[c] != null, v = temVar ? D.var12[c] : D.var12[D.var12.padrao], max = total * (1 + v / 100);
      o('pre').hidden = pad !== 'S';
      conta(o('total'), total);
      o('m2').textContent = BRL2.format(cub);
      o('cod').textContent = 'CUB-RS ' + c + ', ' + D.mes;
      o('min').textContent = BRL0.format(total);
      o('max').textContent = BRL0.format(max);
      o('maxnota').textContent = 'se a alta de 12 meses (+' + PCT.format(v) + '%' + (temVar ? '' : ', do CUB-RS ' + D.var12.padrao) + ') se repetir na obra';
      var lo = total * .9, hi = max * 1.04, fx = R.querySelector('.c27__faixa');
      fx.style.setProperty('--fa', ((total - lo) / (hi - lo) * 100).toFixed(2) + '%');
      fx.style.setProperty('--fb', ((max - lo) / (hi - lo) * 100).toFixed(2) + '%');
      var extras = Array.prototype.slice.call(form.querySelectorAll('[name="extra"]'));
      var marcados = extras.filter(function (x) { return x.checked; });
      var chips = [TIPOS[t].nome, INT.format(a) + ' m²', p + (p > 1 ? ' pavimentos' : ' pavimento'), 'Padrão ' + PAD[pad].toLowerCase()];
      if (marcados.length) chips.push(marcados.length + (marcados.length > 1 ? ' itens à parte' : ' item à parte'));
      o('resumo').innerHTML = ''; chips.forEach(function (x) { var li = d.createElement('li'); li.textContent = x; o('resumo').appendChild(li); });
      var cmp = o('cmp'); cmp.innerHTML = '';
      var tots = f.pads.map(function (x) { return a * D.tab[cod(f, x)]; }), mx = Math.max.apply(null, tots);
      f.pads.forEach(function (x, i) {
        var row = d.createElement('div'); row.className = 'c27__cr' + (x === efet ? ' is-sel' : '');
        row.innerHTML = '<b></b><span class="c27__bar"><span></span></span><em></em>';
        row.querySelector('b').textContent = f.pre === 'GI' ? 'Único' : PAD[x];
        row.querySelector('em').textContent = curto(tots[i]);
        cmp.appendChild(row);
        var bar = row.querySelector('.c27__bar span'); requestAnimationFrame(function () { requestAnimationFrame(function () { bar.style.width = (tots[i] / mx * 100).toFixed(1) + '%'; }); });
      });
      var fora = o('fora'); fora.innerHTML = '';
      marcados.concat(extras.filter(function (x) { return !x.checked; })).forEach(function (x) {
        var li = d.createElement('li'); li.textContent = x.getAttribute('data-t'); if (x.checked) li.className = 'is-sel'; fora.appendChild(li);
      });
      var li2 = d.createElement('li'); li2.textContent = 'Remuneração e impostos da construtora'; fora.appendChild(li2);
      var notas = [];
      if (t === 'sobrado') notas.push('O CUB R1 é calculado para uma casa térrea; para sobrado, usamos o mesmo índice.');
      if (pad === 'S') notas.push('O CUB não tem padrão superior: o valor do alto é o piso.');
      if (t === 'predio') notas.push('Prédios de até 8 pavimentos usam o R8; com 9 ou mais, o R16.');
      if (t === 'comercial') notas.push('Salas e lojas usam o CSL-8 ou o CSL-16, padrão normal.');
      if (t === 'galpao') notas.push('Galpões usam o CUB de galpão industrial (GI).');
      notas.push('A área toda entra pelo mesmo valor por m²; garagens e varandas costumam custar menos.');
      o('metodo').textContent = INT.format(a) + ' m² × ' + BRL2.format(cub) + ' por m² (CUB-RS ' + c + ', ' + D.mes + ') = ' + BRL0.format(total) + '. ' + notas.join(' ');
      var resumo = TIPOS[t].nome + ', ' + INT.format(a) + ' m², ' + p + ' pav., padrão ' + PAD[pad].toLowerCase() + ': ' + BRL0.format(total) + ' a ' + BRL0.format(max) + ' (CUB-RS ' + c + ', ' + D.mes + ')';
      window.BJ_CALC = { resumo: resumo, tipo: t, area: a, pavimentos: p, padrao: pad, cub: cub, codigo: c, total: Math.round(total), maximo: Math.round(max) };
      try { (window.dataLayer = window.dataLayer || []).push({ event: 'calculadora_usada', tipo: t, padrao: pad, area_m2: a, valor_estimado: Math.round(total) }); } catch (e) {}
      form.hidden = true;
      prog.forEach(function (li) { li.classList.add('is-on'); });
      etapa.textContent = 'Resultado';
      R.hidden = false; R.classList.remove('is-in'); void R.offsetWidth; if (!RM) R.classList.add('is-in');
      R.focus({ preventScroll: true }); visivel();
    }
    q('[data-c27-refazer]').addEventListener('click', function () {
      R.hidden = true; form.hidden = false; passos.forEach(function (s) { s.hidden = true; s.classList.remove('is-on', 'is-in'); });
      n = 1; passos[0].hidden = false; passos[0].classList.add('is-on'); vai(1);
    });
    var falar = q('[data-c27-falar]');
    if (falar) falar.addEventListener('click', function () {
      var dest = root.getAttribute('data-destino') || '#orcamento';
      if (dest === 'wa') {
        var num = String((window.BJ_CONFIG || {}).whatsapp || '').replace(/\D/g, '');
        if (num && window.BJ_CALC) falar.href = 'https://wa.me/' + num + '?text=' + encodeURIComponent('Olá! Fiz a simulação no site da Base Jr: ' + window.BJ_CALC.resumo + '. Quero conversar sobre o projeto.');
        return;
      }
      var ta = d.querySelector(dest + ' textarea[name="mensagem"]');
      if (ta && !ta.value && window.BJ_CALC) ta.value = 'Simulei no site: ' + window.BJ_CALC.resumo + '.';
    });
    ajustaTipo();
  });
})();

/* v27e — depoimentos: destaque + dois menores; setas, clique no cartão, arrasto e teclado */
(function () {
  'use strict';
  var d = document, RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  Array.prototype.forEach.call(d.querySelectorAll('[data-pr29]'), function (root) {
    var lista = root.querySelector('.pr29__lista'), cards = Array.prototype.slice.call(root.querySelectorAll('.pr29__c'));
    var pts = Array.prototype.slice.call(root.querySelectorAll('.pr29__pts i')), aviso = root.querySelector('[data-pr29-aviso]');
    var n = cards.length, atual = 0;
    function aplica(i) {
      atual = (i % n + n) % n;
      cards.forEach(function (c, k) {
        var r = (k - atual + n) % n;
        c.setAttribute('data-pos', r === 0 ? 'm' : r === 1 ? 'a' : r === 2 ? 'b' : 'x');
        var bt = c.querySelector('.pr29__ver'); if (bt) bt.tabIndex = r === 1 || r === 2 ? 0 : -1;
      });
      pts.forEach(function (p, k) { p.classList.toggle('is-on', k === atual); });
      var nome = cards[atual].querySelector('figcaption strong');
      if (aviso && nome) aviso.textContent = 'Depoimento ' + (atual + 1) + ' de ' + n + ': ' + nome.textContent;
    }
    function vai(i) {
      if (((i % n) + n) % n === atual) return;
      if (!RM && d.startViewTransition) { d.startViewTransition(function () { aplica(i); }); return; }
      aplica(i);
      if (!RM) { lista.classList.remove('is-troca'); void lista.offsetWidth; lista.classList.add('is-troca'); }
    }
    var arrastou = false;
    root.addEventListener('click', function (e) {
      if (arrastou) { arrastou = false; return; }
      var b = e.target.closest('[data-pr29-passo]'); if (b) { vai(atual + parseInt(b.getAttribute('data-pr29-passo'), 10)); return; }
      var c = e.target.closest('.pr29__c'); if (c && c.getAttribute('data-pos') !== 'm') vai(cards.indexOf(c));
    });
    root.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { vai(atual + 1); e.preventDefault(); }
      if (e.key === 'ArrowLeft') { vai(atual - 1); e.preventDefault(); }
    });
    var x0 = null, y0 = 0;
    lista.addEventListener('pointerdown', function (e) { x0 = e.clientX; y0 = e.clientY; });
    lista.addEventListener('pointerup', function (e) {
      if (x0 === null) return; var dx = e.clientX - x0, dy = e.clientY - y0; x0 = null;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.3) { arrastou = true; setTimeout(function () { arrastou = false; }, 350); vai(atual + (dx < 0 ? 1 : -1)); }
    });
    lista.addEventListener('pointercancel', function () { x0 = null; });
    aplica(0);
  });
})();

/* v27g — galeria do portfólio: filtros, imagem ampliada com setas, teclado e arrasto */
(function () {
  'use strict';
  var d = document, grade = d.querySelector('[data-g27]'); if (!grade) return;
  var itens = Array.prototype.slice.call(grade.querySelectorAll('.g27__i')), filtros = d.querySelector('[data-g27-filtros]'), n = d.querySelector('[data-g27-n]');
  var lb = d.querySelector('[data-g27-lb]'), img = lb.querySelector('[data-g27-img]'), atual = 0, vis = itens;
  if (filtros) filtros.addEventListener('click', function (e) {
    var b = e.target.closest('[data-f]'); if (!b) return; var f = b.getAttribute('data-f');
    filtros.querySelectorAll('[data-f]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
    itens.forEach(function (li) { li.hidden = f !== 'todos' && (' ' + li.getAttribute('data-g27-cat') + ' ').indexOf(' ' + f + ' ') < 0; });
    vis = itens.filter(function (li) { return !li.hidden; });
    if (n) n.textContent = vis.length + (vis.length === 1 ? ' imagem' : ' imagens');
  });
  function mostra(i) {
    atual = (i + vis.length) % vis.length;
    var b = vis[atual].querySelector('[data-g27-abre]');
    img.removeAttribute('src'); img.srcset = b.getAttribute('data-srcset'); img.alt = b.getAttribute('data-alt');
    lb.querySelector('[data-g27-t]').textContent = b.getAttribute('data-titulo');
    lb.querySelector('[data-g27-c]').textContent = b.getAttribute('data-cat');
    lb.querySelector('[data-g27-link]').href = b.getAttribute('data-href');
  }
  grade.addEventListener('click', function (e) {
    var b = e.target.closest('[data-g27-abre]'); if (!b) return;
    vis = itens.filter(function (li) { return !li.hidden; });
    mostra(vis.indexOf(b.closest('.g27__i')));
    if (lb.showModal) lb.showModal(); else lb.setAttribute('open', '');
    d.documentElement.style.overflow = 'hidden';
  });
  function fecha() { if (lb.close) lb.close(); else lb.removeAttribute('open'); }
  lb.addEventListener('close', function () { d.documentElement.style.overflow = ''; var b = vis[atual] && vis[atual].querySelector('button'); if (b) b.focus(); });
  lb.addEventListener('click', function (e) {
    if (e.target.closest('[data-g27-fecha]') || e.target === lb) { fecha(); return; }
    var s = e.target.closest('[data-g27-passo]'); if (s) mostra(atual + parseInt(s.getAttribute('data-g27-passo'), 10));
  });
  lb.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') mostra(atual + 1); if (e.key === 'ArrowLeft') mostra(atual - 1); });
  var x0 = null;
  lb.addEventListener('pointerdown', function (e) { x0 = e.clientX; });
  lb.addEventListener('pointerup', function (e) { if (x0 === null) return; var dx = e.clientX - x0; x0 = null; if (Math.abs(dx) > 50) mostra(atual + (dx < 0 ? 1 : -1)); });
})();

/* v27j — gestões no Sobre: uma foto em foco por vez; dá um destaque, segura e passa devagar para a próxima */
(function () {
  'use strict';
  var d = document, RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  Array.prototype.forEach.call(d.querySelectorAll('[data-gs27]'), function (g) {
    var tr = g.querySelector('[data-gs27-trilho]'); if (!tr) return;
    var orig = Array.prototype.slice.call(tr.children), n = orig.length; if (n < 2) return;
    /* três cópias para dar a volta sem pulo visível */
    orig.forEach(function (li) { var c = li.cloneNode(true); c.classList.remove('is-foco'); c.setAttribute('aria-hidden', 'true'); c.querySelectorAll('img').forEach(function (im) { im.alt = ''; }); tr.appendChild(c); });
    orig.slice().reverse().forEach(function (li) { var c = li.cloneNode(true); c.classList.remove('is-foco'); c.setAttribute('aria-hidden', 'true'); c.querySelectorAll('img').forEach(function (im) { im.alt = ''; }); tr.insertBefore(c, tr.firstChild); });
    var itens = Array.prototype.slice.call(tr.children), i = n, timer = null, pausado = false, sobre = false;
    var ESPERA = 5200, TRANS = 1600;
    function centro(k, sem) {
      var it = itens[k], off = it.offsetLeft + it.offsetWidth / 2 - g.clientWidth / 2;
      tr.classList.toggle('is-sem', !!sem);
      tr.style.transform = 'translate3d(' + (-off) + 'px,0,0)';
      itens.forEach(function (x, j) { x.classList.toggle('is-foco', j === k); });
      if (sem) { void tr.offsetWidth; tr.classList.remove('is-sem'); }
    }
    function vai(k) {
      i = k; centro(i);
      if (i >= 2 * n || i < n) setTimeout(function () { i = ((i - n) % n + n) % n + n; centro(i, true); }, RM ? 0 : TRANS + 30);
    }
    function agenda() { clearTimeout(timer); if (!pausado && !sobre && !RM) timer = setTimeout(function () { vai(i + 1); agenda(); }, ESPERA); }
    g.addEventListener('mouseenter', function () { sobre = true; clearTimeout(timer); });
    g.addEventListener('mouseleave', function () { sobre = false; agenda(); });
    g.addEventListener('focusin', function () { sobre = true; clearTimeout(timer); });
    g.addEventListener('focusout', function () { sobre = false; agenda(); });
    tr.addEventListener('click', function (e) { var li = e.target.closest('.gs27__i'); if (!li || li.classList.contains('is-foco')) return; vai(itens.indexOf(li)); agenda(); });
    g.querySelectorAll('[data-gs27-passo]').forEach(function (b) { b.addEventListener('click', function () { vai(i + parseInt(b.getAttribute('data-gs27-passo'), 10)); agenda(); }); });
    var bp = g.querySelector('[data-gs27-pausa]'), r = g.querySelector('[data-gs27-rotulo]');
    if (bp) bp.addEventListener('click', function () { pausado = !pausado; g.classList.toggle('is-pausado', pausado); bp.setAttribute('aria-pressed', String(pausado)); if (r) r.textContent = pausado ? 'Continuar' : 'Pausar'; agenda(); });
    var x0 = null;
    tr.addEventListener('pointerdown', function (e) { x0 = e.clientX; });
    tr.addEventListener('pointerup', function (e) { if (x0 === null) return; var dx = e.clientX - x0; x0 = null; if (Math.abs(dx) > 40) { vai(i + (dx < 0 ? 1 : -1)); agenda(); } });
    /* só começa a andar quando a seção aparece na tela */
    var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) { es.forEach(function (e) { sobre = !e.isIntersecting; if (e.isIntersecting) agenda(); else clearTimeout(timer); }); }, { threshold: .35 }) : null;
    function inicia() { centro(i, true); if (io) io.observe(g); else agenda(); }
    if (d.readyState === 'complete') inicia(); else addEventListener('load', inicia);
    addEventListener('resize', function () { centro(i, true); });
  });
})();

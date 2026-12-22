/**
 * Receptor dos pedidos do site da Base Jr.
 * Cole este arquivo em uma planilha do Google: Extensões > Apps Script.
 * Passo a passo em docs/registro-de-pedidos.md.
 *
 * O que faz: confere o pedido, grava uma linha na aba "Pedidos" e avisa por e-mail.
 * O site só mostra "registrado" quando recebe {"ok": true} daqui.
 */

var CONFIG = {
  aba: 'Pedidos',
  avisarPara: '',        // e-mail que recebe o aviso; vazio = conta que publicou o script
  maxPorHora: 60         // acima disso recusa, e o site oferece WhatsApp e e-mail
};

// Colunas preenchidas pela equipe: "Situação" e "Observações".
var COLUNAS = ['Recebido em', 'Situação', 'Nome', 'WhatsApp', 'Serviço', 'Cidade', 'Detalhes', 'Estimativa CUB',
  'Origem', 'Mídia', 'Campanha', 'Termo', 'Conteúdo', 'Página de entrada', 'Página do formulário',
  'Aceite', 'Observações', 'ID'];

function doGet() {
  return responder({ ok: true, servico: 'pedidos-base-jr' });
}

function doPost(e) {
  var trava = LockService.getScriptLock();
  try {
    var corpo = e && e.postData && e.postData.contents;
    if (!corpo || corpo.length > 20000) return responder({ ok: false, erro: 'corpo' });
    var p = JSON.parse(corpo);
    if (!p || typeof p !== 'object') return responder({ ok: false, erro: 'corpo' });
    if (p.empresa_site) return responder({ ok: false, erro: 'recusado' });

    var tel = String(p.whatsapp || '').replace(/\D/g, '');
    if (texto(p.nome, 120).length < 2 || !/^[1-9][1-9](9\d{8}|[2-9]\d{7})$/.test(tel) ||
        !texto(p.servico, 80) || !p.consentimento || p.consentimento.aceito !== true ||
        !/^[\w-]{8,64}$/.test(String(p.id || ''))) {
      return responder({ ok: false, erro: 'dados' });
    }

    trava.waitLock(10000);
    var aba = abrirAba();
    if (jaExiste(aba, p.id)) return responder({ ok: true, repetido: true });
    if (excedeuLimite()) return responder({ ok: false, erro: 'limite' });

    var o = p.origem || {};
    gravar(aba, {
      'Recebido em': new Date(),
      'Situação': 'Novo',
      'Nome': celula(p.nome, 120),
      'WhatsApp': celula(p.whatsapp, 30),
      'Serviço': celula(p.servico, 80),
      'Cidade': celula(p.cidade, 120),
      'Detalhes': celula(p.detalhes, 3000, true),
      'Estimativa CUB': celula(p.estimativa_cub, 300),
      'Origem': celula(o.utm_source, 80),
      'Mídia': celula(o.utm_medium, 80),
      'Campanha': celula(o.utm_campaign, 80),
      'Termo': celula(o.utm_term, 80),
      'Conteúdo': celula(o.utm_content, 80),
      'Página de entrada': celula(o.pagina_entrada, 200),
      'Página do formulário': celula(p.pagina, 200),
      'Aceite': celula(p.consentimento.texto, 500),
      'ID': celula(p.id, 64)
    });
    SpreadsheetApp.flush();
    trava.releaseLock();

    // O pedido já está salvo: falha no aviso não pode virar erro para o visitante.
    try { avisar(p); } catch (falha) { console.error('Aviso por e-mail falhou: ' + falha); }
    return responder({ ok: true });
  } catch (erro) {
    console.error(erro);
    return responder({ ok: false, erro: 'interno' });
  } finally {
    if (trava.hasLock()) trava.releaseLock();
  }
}

function abrirAba() {
  var plan = SpreadsheetApp.getActiveSpreadsheet();
  var aba = plan.getSheetByName(CONFIG.aba) || plan.insertSheet(CONFIG.aba);
  var atuais = cabecalho(aba);
  var faltam = COLUNAS.filter(function (c) { return atuais.indexOf(c) === -1; });
  if (faltam.length) {
    aba.getRange(1, atuais.length + 1, 1, faltam.length).setValues([faltam]).setFontWeight('bold');
    aba.setFrozenRows(1);
  }
  return aba;
}

function cabecalho(aba) {
  var n = aba.getLastColumn();
  return n ? aba.getRange(1, 1, 1, n).getValues()[0] : [];
}

// Grava pelo nome da coluna: a equipe pode mudar a ordem ou criar colunas próprias.
function gravar(aba, dados) {
  aba.appendRow(cabecalho(aba).map(function (c) { return dados[c] === undefined ? '' : dados[c]; }));
}

function jaExiste(aba, id) {
  var ultima = aba.getLastRow();
  if (ultima < 2) return false;
  var col = cabecalho(aba).indexOf('ID') + 1;
  return aba.getRange(2, col, ultima - 1, 1).getValues().some(function (l) { return l[0] === id; });
}

function excedeuLimite() {
  var cache = CacheService.getScriptCache();
  var chave = 'h' + Math.floor(Date.now() / 3600000);
  var n = Number(cache.get(chave) || 0) + 1;
  cache.put(chave, String(n), 3600);
  return n > CONFIG.maxPorHora;
}

function avisar(p) {
  var para = CONFIG.avisarPara || Session.getEffectiveUser().getEmail();
  var linhas = [
    'Nome: ' + texto(p.nome, 120), 'WhatsApp: ' + texto(p.whatsapp, 30), 'Serviço: ' + texto(p.servico, 80),
    'Cidade: ' + (texto(p.cidade, 120) || 'não informada'), 'Detalhes: ' + (texto(p.detalhes, 3000, true) || 'não informados')
  ];
  if (p.estimativa_cub) linhas.push('Estimativa CUB: ' + texto(p.estimativa_cub, 300));
  if (p.origem && p.origem.utm_source) linhas.push('Origem: ' + texto(p.origem.utm_source, 80) + ' / ' + texto(p.origem.utm_campaign, 80));
  linhas.push('', 'Planilha: ' + SpreadsheetApp.getActiveSpreadsheet().getUrl());
  MailApp.sendEmail(para, 'Novo pedido pelo site: ' + texto(p.servico, 80), linhas.join('\n'));
}

// Só "Detalhes" guarda quebras de linha; nos demais campos elas viram espaço.
function texto(v, max, linhas) {
  return String(v === undefined || v === null ? '' : v)
    .replace(linhas ? /[\x00-\x09\x0b-\x1f\x7f]/g : /[\x00-\x1f\x7f]+/g, ' ').trim().slice(0, max);
}

// O apóstrofo faz a planilha tratar o valor como texto: nada digitado no site vira fórmula.
function celula(v, max, linhas) {
  var t = texto(v, max, linhas);
  return t ? "'" + t : '';
}

function responder(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

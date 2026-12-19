import re
# -*- coding: utf-8 -*-
"""Gera o site estático da Base Jr em ../../site (ou no diretório passado como argumento).
Uso:  python3 build.py [saida]"""
import json, os, re, sys, time, urllib.parse
from jinja2 import Environment, FileSystemLoader, ChoiceLoader, select_autoescape
from conteudo import SITE, NAV, SERVICOS_FORM, DEPOIMENTOS, PROJETOS, P, CASOS, SERVICOS, SV, FAQ_HOME, POSTS, RESPONSAVEIS, PO, CLIENTES, PARCEIROS
from conteudo import HOME_SERV, HOME_MAIS, DESTAQUES, PILARES, FAQ_HOME_V4, ETAPAS_CURTAS, CLIENTES_TOP
from conteudo import GESTOES, FAQ_HOME_V27, FAQ_SOBRE_V27, RETRATO, INSTITUCIONAIS, EQUIPE_FOTO, EQUIPE, MIDIA, MERCADO, IMG_PROJ
if os.environ.get('WORST') == '1':  # break-ui: dados de pior caso, só para teste (nunca publicar)
    import pior_caso; pior_caso.aplicar()
PRANCHA = os.environ.get('POSICIONAMENTO') == 'prancha'  # v9: repaginada "Caderno de projeto" (usa o conteúdo do modelo Sênior)
SENIOR = os.environ.get('POSICIONAMENTO') in ('senior', 'prancha')
VAR = os.environ.get('VARIANTE', 'a')  # teste A/B: a = controle; b, c, d = variantes (páginas com sufixo, noindex)  # modelo Sênior (comparação de posicionamento)
if SENIOR:
    import senior; senior.aplicar()
    if os.environ.get('POSICIONAMENTO') == 'senior': senior.aplicar_v16(); senior.aplicar_v22(); senior.aplicar_v27()
    if not PRANCHA:  # v14: Movimento Empresa Júnior no rodapé (logo oficial, versão clara)
        INSTITUCIONAIS.append({'nome': 'Brasil Júnior, Confederação Brasileira de Empresas Juniores', 'sub': '', 'arquivo': 'brasil-junior-claro.webp', 'w': 149, 'url': 'https://brasiljunior.org.br', 'cls': 'inst5__mej'})
        INSTITUCIONAIS.append({'nome': 'FEJERS, Federação das Empresas Juniores do Rio Grande do Sul', 'sub': '', 'arquivo': 'fejers-claro.webp', 'w': 86, 'url': 'https://fejers.org.br', 'cls': 'inst5__mej'})

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, '..', '..', 'site')
IMG = json.load(open(os.path.join(AQUI, 'img_meta.json')))
SYMBOL = open(os.path.join(AQUI, 'symbol_inline.svg')).read()
V = time.strftime('%Y%m%d%H%M')
IMG_ALT = {img: alt for _p in PROJETOS for img, alt in zip(_p['imgs'], _p['alts'])}

CHECKLIST = [
    {'t': 'Confira a documentação do terreno', 'd': 'Matrícula atualizada no Registro de Imóveis, IPTU em dia e certidões. Terreno sem matrícula regular trava aprovação e financiamento.'},
    {'t': 'Descubra o que pode ser construído', 'd': 'Consulte as regras do Plano Diretor e do Código de Obras de Santa Maria: recuos, taxa de ocupação, altura e usos permitidos.'},
    {'t': 'Conheça o terreno de verdade', 'd': 'Levantamento topográfico e, quando necessário, sondagem do solo. Eles definem a fundação, um dos itens mais caros e fora do CUB.'},
    {'t': 'Faça um orçamento realista', 'd': 'Use o CUB-RS como referência de custo por m² e reserve margem para itens que ele não inclui (fundações especiais, projetos, taxas, equipamentos).'},
    {'t': 'Contrate o projeto arquitetônico', 'd': 'Planta, cortes e fachadas pensados para a sua rotina e o seu orçamento — e o projeto legal para aprovação.'},
    {'t': 'Garanta os projetos complementares', 'd': 'Estrutural, elétrico e hidrossanitário compatíveis com a arquitetura evitam quebra-quebra e desperdício.'},
    {'t': 'Tenha responsável técnico', 'd': 'Engenheiro (ART) ou arquiteto (RRT) habilitado responde tecnicamente pelo projeto e pela obra.'},
    {'t': 'Aprove o projeto e tire o alvará', 'd': 'Só comece a obra com o projeto aprovado e o alvará de construção emitido pela Prefeitura.'},
    {'t': 'Contrate e acompanhe a obra por escrito', 'd': 'Contratos com escopo, prazos e forma de pagamento; registre fotos, notas fiscais e alterações.'},
    {'t': 'Finalize a documentação', 'd': 'Habite-se na Prefeitura e averbação da construção na matrícula do imóvel: sem isso, a casa “não existe” para venda ou financiamento.'},
]

DS_CORES = [
    {'nome': 'Azul Base', 'hex': '#008EB1', 'uso': 'Autoridade, engenharia. Ícones, bordas, títulos grandes.', 'contraste': '3,8:1 no branco — só texto grande', 'derivado': False},
    {'nome': 'Amarelo Base', 'hex': '#FDBA12', 'uso': 'Exclusivo do CTA principal.', 'contraste': 'Texto #1F2B31 sobre ele: 8,4:1 (AAA)', 'derivado': False},
    {'nome': 'Laranja Base', 'hex': '#E55123', 'uso': 'Arquitetura, rótulo “antes”. Nunca em botões.', 'contraste': 'Branco sobre ele: 3,8:1 — só texto grande', 'derivado': False},
    {'nome': 'Grafite', 'hex': '#374248', 'uso': 'Texto padrão (manual).', 'contraste': '10,3:1 no branco (AAA)', 'derivado': False},
    {'nome': 'Grafite 900', 'hex': '#1F2B31', 'uso': 'Títulos, seções escuras, logo.', 'contraste': '14,5:1 no branco (AAA)', 'derivado': False},
    {'nome': 'Areia', 'hex': '#EAE7E5', 'uso': 'Fundos claros, logo clara.', 'contraste': 'Grafite sobre ela: 8,4:1', 'derivado': False},
    {'nome': 'Verde', 'hex': '#01AA74', 'uso': 'WhatsApp e sucesso.', 'contraste': 'Ícone branco: 3,0:1 (gráfico)', 'derivado': False},
    {'nome': 'Petróleo', 'hex': '#34697B', 'uso': 'Apoio, rótulos de reforma.', 'contraste': 'Branco sobre ele: 6,2:1', 'derivado': False},
    {'nome': 'Azul 700', 'hex': '#00708C', 'uso': 'Links e texto azul pequeno.', 'contraste': '5,7:1 no branco (AA)', 'derivado': True},
    {'nome': 'Azul claro', 'hex': '#7FD3EA', 'uso': 'Azul sobre fundo escuro.', 'contraste': '8,6:1 sobre #1F2B31', 'derivado': True},
    {'nome': 'Amarelo 600', 'hex': '#EBA600', 'uso': 'Hover do CTA.', 'contraste': 'Texto #1F2B31: 7,1:1', 'derivado': True},
    {'nome': 'Areia 50', 'hex': '#F5F3F2', 'uso': 'Fundo de seção suave (50% da areia).', 'contraste': 'Grafite: 9,3:1', 'derivado': True},
    {'nome': 'Texto suave', 'hex': '#5E6A70', 'uso': 'Texto secundário.', 'contraste': '5,6:1 no branco (AA)', 'derivado': True},
]

def brl(v):
    s = f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return 'R$ ' + s
def brl0(v):
    return 'R$ ' + f'{round(v):,}'.replace(',', '.')
def wa(msg):
    return 'https://wa.me/' + SITE['whatsapp'] + '?text=' + urllib.parse.quote(msg)
def strip(html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html)).strip()

_loaders = ([FileSystemLoader(os.path.join(AQUI, 'templates_prancha'))] if PRANCHA else []) + ([FileSystemLoader(os.path.join(AQUI, 'templates_apple'))] if (SENIOR and not PRANCHA) else []) + [FileSystemLoader(os.path.join(AQUI, 'templates'))]
env = Environment(loader=ChoiceLoader(_loaders), autoescape=select_autoescape(['html']), trim_blocks=True, lstrip_blocks=True)
config = {'whatsapp': SITE['whatsapp'], 'telefone': SITE['telefone'], 'email': SITE['email'], 'formEndpoint': SITE['form_endpoint'], 'cub': SITE['cub'], 'clarity': SITE.get('clarity', ''), 'debug': False}
env.globals.update(S=SITE, NAV=NAV, SERVICOS=SERVICOS, SERVICOS_FORM=SERVICOS_FORM, DEP=DEPOIMENTOS, PROJETOS=PROJETOS, P=P, CASOS=CASOS,
                   FAQ_HOME=FAQ_HOME, POSTS=POSTS, RESP=RESPONSAVEIS, CLIENTES=CLIENTES, PARCEIROS=PARCEIROS, SYMBOL=SYMBOL, PO=PO, SV=SV, IMG=IMG, V=V, CHECKLIST=CHECKLIST, DS_CORES=DS_CORES,
                   HOME_SERV=HOME_SERV, HOME_MAIS=HOME_MAIS, DESTAQUES=DESTAQUES, PILARES=PILARES, FAQ_HOME_V4=FAQ_HOME_V4, ETAPAS_CURTAS=ETAPAS_CURTAS, CLIENTES_TOP=CLIENTES_TOP, IMG_ALT=IMG_ALT,
                   INSTITUCIONAIS=INSTITUCIONAIS, RETRATO=RETRATO, GESTOES=GESTOES, FAQ_HOME_V27=FAQ_HOME_V27, FAQ_SOBRE_V27=FAQ_SOBRE_V27, EQUIPE_FOTO=EQUIPE_FOTO, EQUIPE=EQUIPE, MIDIA=MIDIA, MERCADO=MERCADO, IMG_PROJ=IMG_PROJ, CASOS_IDS=[c['projeto'] for c in CASOS],
                   AVIF=os.environ.get('NO_AVIF') != '1', SENIOR=SENIOR, PRANCHA=PRANCHA, APPLE=(SENIOR and not PRANCHA), VAR=VAR, CONFIG_JSON=json.dumps(config, ensure_ascii=False), brl=brl, brl0=brl0, wa=wa)

# teste A/B: versões e resultados do protocolo (página interna testes-ab.html)
AB_VERS = [
    {'id': 'a', 'nome': 'Controle', 'hip': 'O modelo novo com todas as correções da análise. É a base de comparação.', 'home': 'index.html', 'casa': 'projeto-de-casa.html'},
    {'id': 'b', 'nome': 'Prova no topo', 'hip': 'Foto da equipe e um depoimento na primeira tela passam mais confiança e levam mais gente a pedir orçamento.', 'home': 'index-b.html', 'casa': 'projeto-de-casa-b.html'},
    {'id': 'c', 'nome': 'Orçamento direto', 'hip': 'O formulário na primeira tela e uma página 30% mais curta tiram atrito de quem já chega decidido pelo anúncio.', 'home': 'index-c.html', 'casa': 'projeto-de-casa-c.html'},
    {'id': 'd', 'nome': 'WhatsApp primeiro', 'hip': 'No celular, conversar é mais fácil que preencher. O WhatsApp como botão principal deve gerar mais contatos.', 'home': 'index-d.html', 'casa': 'projeto-de-casa-d.html'},
]
try:
    AB_RES = json.load(open(os.path.join(AQUI, 'ab_resultados.json'), encoding='utf-8'))
except Exception:
    AB_RES = None
import senior as _sn
env.globals.update(GRUPOS=_sn.GRUPOS if (SENIOR and not PRANCHA) else None, OCULTOS=_sn.OCULTOS if (SENIOR and not PRANCHA) else set())
env.globals.update(AB_VERS=AB_VERS, AB_RES=AB_RES, AB_DATA='15/12/2026')

D = SITE['dominio']
ORG = {'@context': 'https://schema.org', '@type': 'ProfessionalService', '@id': D + '/#org',
       'name': 'Base Jr', 'alternateName': 'Base Júnior — Empresa Júnior de Engenharia Civil e Arquitetura da UFSM',
       'url': D + '/', 'logo': D + '/assets/img/icon-512.png', 'image': D + '/assets/img/og/home.jpg',
       'description': 'Empresa júnior (associação sem fins lucrativos) de Engenharia Civil e Arquitetura e Urbanismo da UFSM. Projetos de casa, reforma, interiores, comercial, regularização, elétrico e hidrossanitário.',
       'telephone': '+55-55-98100-3212', 'email': SITE['email'], 'foundingDate': '2012',
       'address': {'@type': 'PostalAddress', 'streetAddress': 'Av. Roraima, 1000 – Centro de Tecnologia, sala 229, Camobi', 'addressLocality': 'Santa Maria', 'addressRegion': 'RS', 'postalCode': SITE['cep'], 'addressCountry': 'BR'},
       'areaServed': [{'@type': 'City', 'name': 'Santa Maria'}, {'@type': 'State', 'name': 'Rio Grande do Sul'}],
       'sameAs': [u for u in [SITE['instagram'], SITE['linkedin'], SITE['facebook'], (SITE.get('google') or {}).get('url')] if u],
       'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Serviços', 'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['menu'], 'url': D + '/' + s['slug']}} for s in SERVICOS]}}

def crumbs(itens):
    lst = [{'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': D + '/'}]
    for i, (n, u) in enumerate(itens, 2):
        lst.append({'@type': 'ListItem', 'position': i, 'name': n, 'item': D + '/' + u})
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': lst}
def faqpage(itens):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q['p'], 'acceptedAnswer': {'@type': 'Answer', 'text': strip(q['r'])}} for q in itens if 'PLACEHOLDER' not in q['r']]}

paginas = []
def nbsp_base(html):
    # 'Base Jr' nunca quebra entre as duas palavras (só no texto visível, fora de script/style)
    partes = re.split(r'(<[^>]+>)', html); dentro = None
    for i, t in enumerate(partes):
        if t.startswith('<'):
            tl = t.lower()
            if tl.startswith('<script') or tl.startswith('<style'): dentro = tl[1:7]
            elif dentro and tl.startswith('</' + dentro.strip()): dentro = None
        elif not dentro and 'Base Jr' in t:
            partes[i] = t.replace('Base Jr', 'Base&nbsp;Jr')
    return ''.join(partes)

def add(tpl, out, page, **ctx):
    paginas.append((tpl, out, page, ctx))

add('paginas/home_senior.html' if SENIOR else 'paginas/home.html', 'index.html', {'title': 'Base Jr | Arquitetura e Engenharia em Santa Maria – RS',
    'description': ('Projetos de casa, reforma e comércio em Santa Maria com preço mais acessível. Empresa júnior da UFSM, 14 anos de experiência. Calcule quanto custa construir.' if SENIOR else
                    'Empresa júnior da UFSM: projetos de casa, reforma, interiores, comercial e regularização em Santa Maria, com responsável técnico. Orçamento grátis.'),
    'canonical': '', 'og': 'home', 'cta_href': '#orcamento', 'moments': True, 'close': not SENIOR, 'wa_cta': SENIOR, 'schema': [ORG, faqpage(FAQ_HOME_V27 if SENIOR else FAQ_HOME_V4)]})
for s in SERVICOS:
    add('paginas/lp.html', s['slug'] + '.html', {'moments': True, 'title': s['title'], 'description': s['description'], 'canonical': s['slug'], 'og': s['og'],
        'service': s['valor'], 'wa': s['wa'], 'cta_href': '#orcamento',
        'schema': [{'@context': 'https://schema.org', '@type': 'Service', 'name': s['h1'], 'serviceType': s['menu'], 'description': s['description'],
                    'provider': {'@id': D + '/#org'}, 'areaServed': {'@type': 'City', 'name': 'Santa Maria'}, 'url': D + '/' + s['slug']},
                   faqpage(s['faq']), crumbs([(s['menu'], s['slug'])])]}, sv=s)
add('paginas/portfolio.html', 'portfolio.html', {'title': 'Portfólio de Projetos em Santa Maria | Base Jr', 'nav': 'portfolio',
    'description': 'Projetos reais da Base Jr em Santa Maria e região: casas, reformas, interiores e espaços comerciais, com estudos de caso e antes e depois.',
    'canonical': 'portfolio', 'og': 'portfolio', 'schema': [crumbs([('Portfólio', 'portfolio')])]})
if SENIOR and not PRANCHA and VAR == 'a':
    add('paginas/testes.html', 'testes-ab.html', {'title': 'Teste A/B do site | Base Jr', 'description': 'Página interna do teste A/B.', 'canonical': 'testes-ab', 'noindex': True, 'nav': ''})
add('paginas/sobre_senior.html' if SENIOR else 'paginas/sobre.html', 'sobre.html', {'title': ('Sobre nós | Base Jr, empresa júnior de arquitetura e engenharia da UFSM' if SENIOR else 'Por que Contratar uma Empresa Júnior? | Sobre a Base Jr (UFSM)'), 'nav': 'sobre',
    'description': 'Conheça a Base Jr, empresa júnior de Engenharia Civil e Arquitetura da UFSM desde 2012: como garantimos a qualidade e para onde vai o valor do seu projeto.',
    'canonical': 'sobre', 'schema': [ORG, crumbs([('Sobre', 'sobre')])] + ([faqpage(FAQ_SOBRE_V27)] if SENIOR else [])})
if not (SENIOR and not PRANCHA): add('paginas/calculadora.html', 'calculadora-custo-de-obra.html', {'title': ('Quanto custa construir em Santa Maria? Calculadora pelo CUB-RS | Base Jr' if SENIOR else 'Calculadora de Custo de Obra (CUB-RS 2026) | Base Jr'), 'nav': 'calculadora',
    'description': ('Simule o custo de uma casa, sobrado, prédio ou galpão em Santa Maria pelo CUB-RS de novembro de 2026 (Sinduscon-RS), com faixa de valores, premissas e fontes.' if SENIOR else 'Quanto custa construir uma casa em Santa Maria? Calcule grátis pelo CUB-RS de novembro de 2026 (Sinduscon-RS) e veja o que o valor não inclui.'),
    'canonical': 'calculadora-custo-de-obra', 'og': 'calculadora', 'wa': 'Olá! Usei a calculadora de custo de obra no site da Base Jr e quero conversar sobre o projeto da minha casa.',
    'cta_href': ('#orcamento' if SENIOR else 'projeto-de-casa.html#orcamento'), 'schema': [crumbs([('Calculadora de custo de obra', 'calculadora-custo-de-obra')])]})
add('paginas/checklist.html', 'checklist-antes-de-construir.html', {'title': 'Checklist Grátis: Antes de Construir em Santa Maria | Base Jr',
    'description': 'Baixe grátis o checklist com os 10 passos antes de construir sua casa em Santa Maria: terreno, regras da Prefeitura, orçamento, projetos e habite-se.',
    'canonical': 'checklist-antes-de-construir', 'og': 'projeto-de-casa', 'cta_href': 'projeto-de-casa.html#orcamento', 'schema': [crumbs([('Checklist antes de construir', 'checklist-antes-de-construir')])]})
add('paginas/obrigado.html', 'obrigado.html', {'title': 'Pedido recebido! | Base Jr', 'description': 'Recebemos seu pedido. A Base Jr responde em até 24h úteis.', 'canonical': 'obrigado', 'noindex': True})
add('paginas/blog.html', 'blog.html', {'title': 'Blog Base Jr | Obra e Reforma em Santa Maria', 'nav': 'blog',
    'description': 'Guias da Base Jr sobre custo de obra, reforma, regularização e projetos em Santa Maria – RS, em linguagem simples.', 'canonical': 'blog'})
ctas = {'quanto-custa-construir-casa-santa-maria': ('Quer acertar o tamanho e o custo da sua casa?', 'Um bom projeto define a área certa antes da obra. Peça um orçamento gratuito do projeto da sua casa.', 'projeto-de-casa.html#orcamento', 'post_cub'),
        'precisa-de-projeto-para-reformar': ('Vai reformar? Planeje antes de quebrar', 'Projeto de reforma e plano de reforma com ART/RRT para condomínio. Orçamento gratuito em até 24h úteis.', 'reforma-e-interiores.html#orcamento', 'post_reforma')}
for p in POSTS:
    t, tx, href, tpl = ctas[p['slug']]
    post = dict(p, cta_titulo=t, cta_texto=tx, cta_href=href)
    add('paginas/' + tpl + '.html', 'blog/' + p['slug'] + '.html', {'title': p['seo_title'], 'description': p['resumo'], 'canonical': 'blog/' + p['slug'], 'og_type': 'article',
        'og': 'calculadora' if 'custa' in p['slug'] else 'reforma-e-interiores', 'nav': 'blog', 'cta_href': '../' + href,
        'schema': [{'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['titulo'], 'datePublished': p['data'], 'author': {'@type': 'Organization', 'name': 'Base Jr'},
                    'publisher': {'@id': D + '/#org'}, 'mainEntityOfPage': D + '/blog/' + p['slug'], 'image': D + '/assets/img/projetos/' + p['img'] + '-1200.webp'},
                   crumbs([('Blog', 'blog'), (p['titulo'], 'blog/' + p['slug'])])]}, post=post)
for pj in PROJETOS:
    relacionados = [q for q in PROJETOS if q['id'] != pj['id'] and q['servico'] == pj['servico']][:3]
    if len(relacionados) < 3:
        relacionados += [q for q in PROJETOS if q['id'] != pj['id'] and q not in relacionados][:3 - len(relacionados)]
    caso = next((c for c in CASOS if c['projeto'] == pj['id']), None)
    add('paginas/projeto.html', 'projetos/' + pj['id'] + '.html', {'moments': True,
        'title': (pj['titulo'] + ' | Projeto Base Jr em Santa Maria')[:70], 'nav': 'portfolio',
        'description': (pj['resumo'] + (' Projeto da Base Jr em Santa Maria.' if SENIOR else ' Projeto da Base Jr, empresa júnior da UFSM.'))[:158],
        'canonical': 'projetos/' + pj['id'], 'service': SV[pj['servico']]['valor'], 'wa': SV[pj['servico']]['wa'],
        'cta_href': '../' + pj['servico'] + '.html#orcamento',
        'schema': [{'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': pj['titulo'], 'description': pj['resumo'],
                    'image': [D + '/assets/img/projetos/' + i + '-800.webp' for i in pj['imgs']], 'creator': {'@id': D + '/#org'}},
                   crumbs([('Portfólio', 'portfolio'), (pj['titulo'], 'projetos/' + pj['id'])])]},
        pj=pj, caso=caso, relacionados=relacionados,
        antes=next((i for i in pj['imgs'] if 'antes' in i), None), depois=[i for i in pj['imgs'] if 'antes' not in i])
add('paginas/privacidade.html', 'politica-de-privacidade.html', {'title': 'Política de Privacidade | Base Jr', 'description': 'Como a Base Jr trata seus dados pessoais, conforme a LGPD.', 'canonical': 'politica-de-privacidade'})
add('paginas/design_system.html', 'design-system.html', {'title': 'Design system | Base Jr', 'description': 'Referência interna de cores, tipografia e componentes.', 'canonical': 'design-system', 'noindex': True})
add('paginas/p404.html', '404.html', {'title': 'Página não encontrada | Base Jr', 'description': 'Página não encontrada.', 'canonical': '404', 'noindex': True})

for tpl, out, page, ctx in paginas:
    B = '../' * out.count('/')
    html = env.get_template(tpl).render(page=page, B=B, **ctx)
    caminho = os.path.join(SAIDA, out)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    html = nbsp_base(html)
    open(caminho, 'w', encoding='utf-8').write(html)

# sitemap, robots, manifest
hoje = time.strftime('%Y-%m-%d')
urls = [p[2]['canonical'] for p in paginas if not p[2].get('noindex')]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{D}/{u}</loc><lastmod>{hoje}</lastmod></url>\n' for u in urls) + '</urlset>\n'
open(os.path.join(SAIDA, 'sitemap.xml'), 'w').write(sm)
open(os.path.join(SAIDA, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /obrigado\nDisallow: /design-system\n\nSitemap: {D}/sitemap.xml\n')
open(os.path.join(SAIDA, 'site.webmanifest'), 'w').write(json.dumps({'name': 'Base Jr', 'short_name': 'Base Jr', 'icons': [
    {'src': 'assets/img/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'assets/img/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}],
    'theme_color': '#1F2B31', 'background_color': '#FFFFFF', 'display': 'browser'}, ensure_ascii=False))
print(f'{len(paginas)} páginas geradas em {os.path.abspath(SAIDA)}')

# -*- coding: utf-8 -*-
"""Gerador estático da Base Jr. — Digital Experience 2027.
Uso:
  Prévia (noindex, padrão seguro):  python gerador/build.py .
  Produção (basejr.com.br):         PRODUCAO=1 python gerador/build.py .
"""
import json, os, re, sys, time, urllib.parse
from jinja2 import Environment, FileSystemLoader, ChoiceLoader, select_autoescape
from conteudo import (
    SITE, NAV, SERVICOS_FORM, DEPOIMENTOS, PROJETOS, P, CASOS, SERVICOS, SV,
    FAQ_HOME, POSTS, RESPONSAVEIS, PO, CLIENTES, PARCEIROS,
    HOME_SERV, HOME_MAIS, DESTAQUES, PILARES, FAQ_HOME_V4, ETAPAS_CURTAS, CLIENTES_TOP,
    GESTOES, FAQ_HOME_V27, FAQ_SOBRE_V27, RETRATO, INSTITUCIONAIS, EQUIPE_FOTO, EQUIPE,
    MIDIA, MERCADO, IMG_PROJ
)

PRODUCAO = os.environ.get('PRODUCAO') == '1'

# Exclui projetos marcados como fora do acervo autorizado da Base Jr. (ex.: 'escritorio')
EXCLUIDOS = {'escritorio'}
PROJETOS[:] = [p for p in PROJETOS if p['id'] not in EXCLUIDOS]
for _k in EXCLUIDOS:
    P.pop(_k, None)
CASOS[:] = [c for c in CASOS if c['projeto'] not in EXCLUIDOS]
for _p in PROJETOS:
    if _p.get('avaliacao', '').startswith('NPS 100'):
        _p['avaliacao'] = 'Nota máxima na pesquisa de satisfação desta entrega'

# Adiciona logos institucionais MEJ no rodapé (evitando duplicação)
_arquivos_inst = {i['arquivo'] for i in INSTITUCIONAIS}
if 'brasil-junior-claro.webp' not in _arquivos_inst:
    INSTITUCIONAIS.append({
        'nome': 'Brasil Júnior — Confederação Brasileira de Empresas Juniores',
        'sub': '', 'arquivo': 'brasil-junior-claro.webp', 'w': 149,
        'url': 'https://brasiljunior.org.br', 'cls': 'inst5__mej'
    })
if 'fejers-claro.webp' not in _arquivos_inst:
    INSTITUCIONAIS.append({
        'nome': 'FEJERS — Federação das Empresas Juniores do Rio Grande do Sul',
        'sub': '', 'arquivo': 'fejers-claro.webp', 'w': 86,
        'url': 'https://fejers.org.br', 'cls': 'inst5__mej'
    })

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, '..')
IMG = json.load(open(os.path.join(AQUI, 'img_meta.json'), encoding='utf-8'))
SYMBOL = open(os.path.join(AQUI, 'symbol_inline.svg'), encoding='utf-8').read()
V = time.strftime('%Y%m%d%H%M')
IMG_ALT = {img: alt for _p in PROJETOS for img, alt in zip(_p['imgs'], _p['alts'])}

# Blog: o mais recente primeiro (vira o destaque). Em datas iguais, vale a ordem em conteudo.py.
POSTS.sort(key=lambda p: p['data'], reverse=True)

# Portfólio: composição do mosaico, calculada para cada filtro (a galeria nunca fica com buracos)
FILTROS_PF = ('todos', 'residencial', 'reforma', 'comercial')

def mosaico(projetos):
    """Encaixa os projetos em blocos de 2 ou 3 numa grade de 12 colunas, na ordem de leitura."""
    baixa = [IMG[p['imgs'][0]]['w'] < 1200 for p in projetos]
    blocos = {  # (linha, coluna, altura, largura)
        'esq': [(0, 1, 4, 8), (0, 9, 2, 4), (2, 9, 2, 4)],
        'dir': [(0, 1, 2, 4), (0, 5, 4, 8), (2, 1, 2, 4)],
        'par': [(0, 1, 3, 7), (0, 8, 3, 5)],
        'rap': [(0, 1, 3, 5), (0, 6, 3, 7)],
        'tri': [(0, 1, 4, 4), (0, 5, 4, 4), (0, 9, 4, 4)],
        'um': [(0, 1, 4, 12)],
    }
    ciclo, saida, linha, i, g = ('esq', 'par', 'dir', 'rap', 'tri'), [], 1, 0, 0
    n = len(projetos)
    while i < n:
        falta, b = n - i, ciclo[g % 5]
        if falta == 1:
            b = 'um'
        elif falta in (2, 4) and len(blocos[b]) == 3:
            b = 'par'
        elif falta == 3 and len(blocos[b]) == 2:
            b = 'esq'
        # foto pequena não vai para a vaga maior
        if b == 'esq' and baixa[i]:
            b = 'dir'
        if b == 'dir' and baixa[i + 1]:
            b = 'tri' if baixa[i] else 'esq'
        for (l, c, h, w) in blocos[b]:
            saida.append({'area': f'{linha + l}/{c}/{linha + l + h}/{c + w}', 'grande': w >= 7 or (h == 4), 'larga': 0})
        linha += blocos[b][0][2] if b != 'dir' else 4
        i += len(blocos[b])
        g += 1
    # telas estreitas: uma larga e duas em pé, repetindo
    for k in range(0, n, 3):
        if n - k != 2:
            saida[k]['larga'] = 1
    return saida

MOSAICO = {p['id']: {} for p in PROJETOS}
for _f in FILTROS_PF:
    _lista = [p for p in PROJETOS if _f == 'todos' or _f in p['cat'].split()]
    for _p, _m in zip(_lista, mosaico(_lista)):
        MOSAICO[_p['id']][_f] = _m

_sem_nota = [d['nome'] for d in DEPOIMENTOS.values() if d.get('estrelas_confirmar')]
if _sem_nota:
    print('AVISO: cinco estrelas sem nota registrada, confirmar antes de publicar: ' + ', '.join(_sem_nota))

CHECKLIST = [
    {'t': 'Confira a documentação do terreno', 'd': 'Matrícula atualizada no Registro de Imóveis, IPTU em dia e certidões. Terreno sem matrícula regular trava aprovação e financiamento.'},
    {'t': 'Descubra o que pode ser construído', 'd': 'Consulte as regras do Plano Diretor e do Código de Obras de Santa Maria: recuos, taxa de ocupação, altura e usos permitidos.'},
    {'t': 'Conheça o terreno de verdade', 'd': 'Levantamento topográfico e, quando necessário, sondagem do solo. Eles definem a fundação, um dos itens mais sensíveis e fora do CUB.'},
    {'t': 'Faça um planejamento realista de custos', 'd': 'Use o CUB-RS como referência inicial por m² e reserve margem para itens que ele não inclui (fundações especiais, projetos, taxas, equipamentos).'},
    {'t': 'Contrate o projeto arquitetônico', 'd': 'Planta, cortes e fachadas pensados para sua rotina e orçamento — e o projeto legal para aprovação na Prefeitura.'},
    {'t': 'Compatibilize os projetos complementares', 'd': 'Estrutural, elétrico e hidrossanitário integrados à arquitetura evitam quebra-quebra e retrabalho na obra.'},
    {'t': 'Conte com responsável técnico habilitado', 'd': 'Engenheiro (ART/CREA) ou arquiteto (RRT/CAU) responde tecnicamente pelo projeto e pela execução.'},
    {'t': 'Aprove o projeto e tire o alvará', 'd': 'Inicie a construção somente após a aprovação do projeto e a emissão do alvará pela Prefeitura.'},
    {'t': 'Contrate e acompanhe a obra por escrito', 'd': 'Contratos com escopo, prazos e etapas de pagamento; registre notas fiscais, fotos e eventuais alterações.'},
    {'t': 'Finalize a documentação pós-obra', 'd': 'Habite-se na Prefeitura e averbação da construção na matrícula do imóvel: indispensáveis para venda regular ou financiamento.'},
]

DS_CORES = [
    {'nome': 'Deep Orange (Primária)', 'hex': '#DD4C07', 'uso': 'Assinatura visual e ação comercial: CTAs primários unificados em #C84305 AA em todas as páginas e textos de acento em #B93D04.', 'contraste': 'CTA #C84305 + branco: 4,9:1 (AA) · Texto #B93D04: 5,6:1 (AA)'},
    {'nome': 'White (Primária)', 'hex': '#FFFFFF', 'uso': 'Base de leitura, espaço negativo, cards e respiro entre seções.', 'contraste': 'Grafite #181A1C sobre branco: 17,4:1 (AAA)'},
    {'nome': 'Turquoise Blue (Secundária)', 'hex': '#00A5C5', 'uso': 'Degradê com o azul-marinho (#122942 → #0B4A5C) no card de Projeto arquitetônico, no card ativo de avaliações, no fechamento e no rodapé; filetes e links técnicos (#006A80 AA).', 'contraste': 'Degradê #0B4A5C + branco: 9,8:1 (AAA) · Link #006A80: 6,1:1 (AA)'},
    {'nome': 'Tangerine Yellow (Secundária)', 'hex': '#FFD000', 'uso': 'Estrelas de avaliações e valor estimado sobre azul-marinho.', 'contraste': 'Sobre #122942: 10,0:1 (AAA)'},
    {'nome': 'Azul-Marinho (Apoio)', 'hex': '#122942', 'uso': 'Estrutura institucional, fechamento eq27, calculadora CUB-RS, painel técnico de etapas e base do rodapé.', 'contraste': 'Branco sobre #122942: 14,8:1 (AAA) · CTA laranja: 3,2:1 (SC 1.4.11)'},
    {'nome': 'Verde Semântico (Apoio)', 'hex': '#00875A', 'uso': 'Confirmação e envio pós-formulário (handoff WhatsApp e página de confirmação).', 'contraste': 'Branco sobre #00875A: 4,55:1 (WCAG AA)'},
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

def trunc_words(texto, limite):
    t = re.sub(r'\s+', ' ', str(texto or '')).strip()
    if len(t) <= limite:
        return t
    cut = t[:limite + 1].rsplit(' ', 1)[0]
    if not cut:
        cut = t[:limite]
    return cut.rstrip(' ,;:-–—.')

env = Environment(
    loader=ChoiceLoader([
        FileSystemLoader(os.path.join(AQUI, 'templates_2027')),
        FileSystemLoader(os.path.join(AQUI, 'templates')),
    ]),
    autoescape=select_autoescape(['html']),
    trim_blocks=True,
    lstrip_blocks=True,
)
env.tests['search'] = lambda val, pat: bool(re.search(pat, str(val)))

if SITE['form_endpoint']:
    if not SITE['form_endpoint'].startswith('https://'):
        raise SystemExit("SITE['form_endpoint'] precisa começar com https://")
    if not SITE['form_retencao']:
        print("AVISO: formulário ligado sem SITE['form_retencao']; a Política de Privacidade não informa o prazo de guarda.")

config = {
    'whatsapp': SITE['whatsapp'],
    'telefone': SITE['telefone'],
    'email': SITE['email'],
    'formEndpoint': SITE['form_endpoint'],
    'cub': SITE['cub'],
    'gtm': SITE['gtm'] if (SITE.get('gtm') and 'XXXX' not in SITE['gtm']) else '',
    'clarity': SITE.get('clarity', ''),
    'debug': False,
}
env.globals.update(
    S=SITE, NAV=NAV, SERVICOS=SERVICOS, SERVICOS_FORM=SERVICOS_FORM, DEP=DEPOIMENTOS,
    PROJETOS=PROJETOS, P=P, CASOS=CASOS, FAQ_HOME=FAQ_HOME, POSTS=POSTS, RESP=RESPONSAVEIS,
    PO=PO, SV=SV, CLIENTES=CLIENTES, PARCEIROS=PARCEIROS, SYMBOL=SYMBOL, IMG=IMG, V=V,
    CHECKLIST=CHECKLIST, DS_CORES=DS_CORES, INSTITUCIONAIS=INSTITUCIONAIS,
    GESTOES=GESTOES, FAQ_HOME_V27=FAQ_HOME_V27, FAQ_SOBRE_V27=FAQ_SOBRE_V27,
    IMG_ALT=IMG_ALT, MOSAICO=MOSAICO, IMG_PROJ=IMG_PROJ, PRODUCAO=PRODUCAO,
    CONFIG_JSON=json.dumps(config, ensure_ascii=False),
    brl=brl, brl0=brl0, wa=wa,
)

D = SITE['dominio']
AREA_SERVED_REAL = [
    {'@type': 'City', 'name': 'Santa Maria'},
    {'@type': 'AdministrativeArea', 'name': 'Região Central do Rio Grande do Sul'},
]
ORG_MIN = {
    '@type': 'Organization',
    '@id': D + '/#org',
    'name': 'Base Jr.',
    'url': D + '/',
    'logo': {'@type': 'ImageObject', 'url': D + '/assets/img/icon-512.png'},
}
ORG = {
    '@context': 'https://schema.org',
    '@type': ['Organization', 'LocalBusiness'],
    '@id': D + '/#org',
    'name': 'Base Jr.',
    'alternateName': 'Base Júnior — Empresa Júnior de Engenharia Civil e Arquitetura da UFSM',
    'url': D + '/',
    'logo': {'@type': 'ImageObject', 'url': D + '/assets/img/icon-512.png'},
    'image': D + '/assets/img/og/home.jpg',
    'description': 'Empresa júnior (associação civil sem fins lucrativos) de Engenharia Civil e Arquitetura e Urbanismo vinculada à UFSM. Projetos residenciais, reformas, interiores, comercial, regularização e complementares em Santa Maria – RS.',
    'telephone': '+55-55-98100-3212',
    'email': SITE['email'],
    'foundingDate': '2012',
    'address': {
        '@type': 'PostalAddress',
        'streetAddress': 'Av. Roraima, 1000 – Centro de Tecnologia, sala 229, Camobi',
        'addressLocality': 'Santa Maria',
        'addressRegion': 'RS',
        'postalCode': SITE['cep'],
        'addressCountry': 'BR',
    },
    'areaServed': AREA_SERVED_REAL,
    'contactPoint': [{
        '@type': 'ContactPoint',
        'telephone': '+55-55-98100-3212',
        'email': SITE['email'],
        'contactType': 'atendimento ao cliente',
        'areaServed': 'BR',
        'availableLanguage': 'Portuguese',
    }],
    'sameAs': [u for u in [SITE['instagram'], SITE['linkedin'], SITE['facebook']] if u],
    'hasOfferCatalog': {
        '@type': 'OfferCatalog',
        'name': 'Serviços',
        'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['menu'], 'url': D + '/' + s['slug']}}
            for s in SERVICOS
        ],
    },
}
WEBSITE = {
    '@context': 'https://schema.org',
    '@type': 'WebSite',
    '@id': D + '/#website',
    'url': D + '/',
    'name': 'Base Jr.',
    'alternateName': 'Base Júnior',
    'inLanguage': 'pt-BR',
    'publisher': {'@id': D + '/#org'},
}

def crumbs(itens):
    lst = [{'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': D + '/'}]
    for i, (n, u) in enumerate(itens, 2):
        lst.append({'@type': 'ListItem', 'position': i, 'name': n, 'item': D + '/' + u})
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': lst}

def faqpage(itens):
    return {
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        'mainEntity': [
            {'@type': 'Question', 'name': q['p'], 'acceptedAnswer': {'@type': 'Answer', 'text': strip(q['r'])}}
            for q in itens if 'PLACEHOLDER' not in q['r']
        ],
    }

paginas = []
def add(tpl, out, page, **ctx):
    paginas.append((tpl, out, page, ctx))

# 1. Home
add('paginas/home.html', 'index.html', {
    'title': 'Base Jr. | Arquitetura e Engenharia Civil em Santa Maria',
    'description': 'Projetos de casas, reformas, comerciais e regularização em Santa Maria (UFSM), com RRT/ART profissional. Retorno inicial em até 24h úteis.',
    'canonical': '',
    'og': 'home',
    'wa': 'Olá! Vim pelo site da Base Jr. e gostaria de conversar sobre um orçamento de projeto.',
    'cta_href': 'contato.html',
    'schema': [ORG, WEBSITE, faqpage(FAQ_HOME_V27)],
})

# 2. Serviços
for s in SERVICOS:
    add('paginas/lp.html', s['slug'] + '.html', {
        'title': s['title'],
        'description': s['description'],
        'canonical': s['slug'],
        'og': s['og'],
        'service': s['valor'],
        'wa': s['wa'],
        'cta_href': '#orcamento',
        'schema': [
            {
                '@context': 'https://schema.org',
                '@type': 'Service',
                'name': s['h1'],
                'serviceType': s['menu'],
                'description': s['description'],
                'provider': ORG_MIN,
                'areaServed': AREA_SERVED_REAL,
                'url': D + '/' + s['slug'],
            },
            faqpage(s['faq']),
            crumbs([(s['menu'], s['slug'])]),
        ],
    }, sv=s)

# 3. Portfólio + Projetos individuais
add('paginas/portfolio.html', 'portfolio.html', {
    'title': 'Projetos e Portfólio em Santa Maria | Base Jr.',
    'nav': 'portfolio',
    'description': 'Arquivo de projetos da Base Jr. em Santa Maria: arquitetura residencial, reformas, interiores e projetos comerciais com fichas técnicas.',
    'canonical': 'portfolio',
    'og': 'portfolio',
    'wa': 'Olá! Vi o portfólio da Base Jr. e gostaria de conversar sobre um orçamento de projeto.',
    'schema': [crumbs([('Projetos', 'portfolio')])],
})

for pj in PROJETOS:
    relacionados = [q for q in PROJETOS if q['id'] != pj['id'] and q['servico'] == pj['servico']][:3]
    if len(relacionados) < 3:
        relacionados += [q for q in PROJETOS if q['id'] != pj['id'] and q not in relacionados][:3 - len(relacionados)]
    caso = next((c for c in CASOS if c['projeto'] == pj['id']), None)
    pj_title = trunc_words(pj['titulo'], 48) + ' | Base Jr.'
    desc_full = pj['resumo'].rstrip('.') + '. Projeto da Base Jr. (UFSM) em Santa Maria.'
    if len(desc_full) <= 155:
        pj_desc = desc_full
    else:
        pj_desc = trunc_words(pj['resumo'], 121) + ' — Base Jr. (UFSM), Santa Maria.'
    add('paginas/projeto.html', 'projetos/' + pj['id'] + '.html', {
        'title': pj_title,
        'nav': 'portfolio',
        'description': pj_desc,
        'canonical': 'projetos/' + pj['id'],
        'og': SV[pj['servico']]['og'],
        'service': SV[pj['servico']]['valor'],
        'wa': f"Olá! Vi o projeto {pj['titulo']} no portfólio da Base Jr. e quero conversar sobre um projeto parecido.",
        'cta_href': '../contato.html',
        'schema': [
            {
                '@context': 'https://schema.org',
                '@type': 'CreativeWork',
                'name': pj['titulo'],
                'description': pj['resumo'],
                'image': [D + '/assets/img/projetos/' + i + '-800.webp' for i in pj['imgs']],
                'creator': ORG_MIN,
            },
            crumbs([('Projetos', 'portfolio'), (pj['titulo'], 'projetos/' + pj['id'])]),
        ],
    }, pj=pj, caso=caso, relacionados=relacionados,
       antes=next((i for i in pj['imgs'] if 'antes' in i), None),
       depois=[i for i in pj['imgs'] if 'antes' not in i])

# 4. Institucionais (Sobre, Transparência, Contato)
add('paginas/sobre.html', 'sobre.html', {
    'title': 'Sobre a Base Jr. | Arquitetura e Engenharia da UFSM',
    'nav': 'sobre',
    'description': 'Conheça a Base Jr., empresa júnior da UFSM desde 2012: história, Movimento Empresa Júnior, acompanhamento técnico e impacto em Santa Maria.',
    'canonical': 'sobre',
    'wa': 'Olá! Conheci a Base Jr. pelo site e gostaria de conversar sobre um projeto.',
    'schema': [ORG, crumbs([('Sobre', 'sobre')]), faqpage(FAQ_SOBRE_V27)],
})

add('paginas/transparencia.html', 'transparencia.html', {
    'title': 'Transparência Institucional | Base Jr. (UFSM)',
    'nav': 'sobre',
    'description': 'Informações institucionais verificadas da Base Jr., base legal (Lei nº 13.267/2016), vínculo com a UFSM e orientações para solicitação de documentos.',
    'canonical': 'transparencia',
    'schema': [ORG, crumbs([('Sobre', 'sobre'), ('Transparência', 'transparencia')])],
})

add('paginas/contato.html', 'contato.html', {
    'title': 'Contato e Orçamento de Projetos | Base Jr. UFSM',
    'nav': 'contato',
    'description': 'Fale com a Base Jr. em Santa Maria (CT/UFSM, sala 229). Solicite uma avaliação inicial para projeto residencial, reforma, comercial ou regularização.',
    'canonical': 'contato',
    'wa': 'Olá! Vim pela página de Contato da Base Jr. e gostaria de conversar sobre um projeto.',
    'schema': [ORG, crumbs([('Contato', 'contato')])],
})

# 5. Ferramentas (Calculadora CUB-RS + Checklist)
add('paginas/calculadora.html', 'calculadora-custo-de-obra.html', {
    'title': 'Quanto Custa Construir em Santa Maria? CUB-RS | Base Jr.',
    'description': 'Simule uma estimativa preliminar de custo de obra em Santa Maria pelo CUB-RS (Sinduscon-RS), com faixa por padrão, premissas e limitações.',
    'canonical': 'calculadora-custo-de-obra',
    'og': 'calculadora',
    'wa': 'Olá! Usei a estimativa CUB-RS no site da Base Jr. e gostaria de conversar sobre o meu projeto.',
    'schema': [crumbs([('Estimativa CUB-RS', 'calculadora-custo-de-obra')])],
})

add('paginas/checklist.html', 'checklist-antes-de-construir.html', {
    'title': 'Checklist: 10 Passos Antes de Construir | Base Jr. UFSM',
    'description': 'Guia prático e PDF com 10 passos antes de construir em Santa Maria: terreno, Plano Diretor, planejamento pelo CUB-RS, projetos, alvará e habite-se.',
    'canonical': 'checklist-antes-de-construir',
    'og': 'projeto-de-casa',
    'wa': 'Olá! Vi o checklist antes de construir no site da Base Jr. e quero conversar sobre meu projeto.',
    'schema': [crumbs([('Checklist antes de construir', 'checklist-antes-de-construir')])],
})

# 6. Blog / Conteúdo
add('paginas/blog.html', 'blog.html', {
    'title': 'Guias de Obra e Reforma em Santa Maria | Base Jr.',
    'nav': 'blog',
    'description': 'Guias práticos da Base Jr. sobre CUB-RS, reforma em apartamento (NBR 16280), regularização e projetos em Santa Maria – RS.',
    'canonical': 'blog',
    'schema': [
        crumbs([('Conteúdo', 'blog')]),
        {
            '@context': 'https://schema.org',
            '@type': 'CollectionPage',
            'url': D + '/blog',
            'name': 'Guias para construir, reformar e regularizar em Santa Maria',
            'inLanguage': 'pt-BR',
            'mainEntity': {
                '@type': 'ItemList',
                'itemListElement': [
                    {'@type': 'ListItem', 'position': i, 'url': D + '/blog/' + p['slug']}
                    for i, p in enumerate(POSTS, 1)
                ],
            },
        },
    ],
})

ctas_blog = {
    'quanto-custa-construir-casa-santa-maria': (
        'Quer planejar o tamanho e o escopo da sua casa antes da obra?',
        'Converse com nossa equipe sobre o seu terreno e receba orientação sobre o projeto arquitetônico.',
        'projeto-de-casa.html#orcamento',
        'post_cub',
        'Quanto Custa Construir em Santa Maria (CUB-RS) | Base Jr.',
    ),
    'precisa-de-projeto-para-reformar': (
        'Vai reformar casa ou apartamento em Santa Maria?',
        'Planeje layout, marcenaria, instalações e plano de reforma (NBR 16280) com acompanhamento técnico.',
        'reforma-e-interiores.html#orcamento',
        'post_reforma',
        'Precisa de Projeto para Reformar? NBR 16280 | Base Jr.',
    ),
}
for p in POSTS:
    if p['slug'] in ctas_blog:
        t, tx, href, tpl, seo_title = ctas_blog[p['slug']]
        post = dict(p, cta_titulo=t, cta_texto=tx, cta_href=href)
        page_og = 'calculadora' if 'custa' in p['slug'] else 'reforma-e-interiores'
    else:
        tpl = 'post'
        post = dict(p)
        raw_t = p.get('seo_title') or p['titulo']
        seo_title = raw_t if 'Base Jr.' in raw_t else (trunc_words(raw_t, 48) + ' | Base Jr.')
        page_og = p.get('og') or 'home'
    post_img_url = (
        D + '/assets/img/projetos/' + p['img'] + '-1200.webp'
        if p.get('img') else
        D + '/assets/img/og/' + page_og + '.jpg'
    )
    post_author = (
        {'@type': 'Person', 'name': p['autor'], 'affiliation': ORG_MIN}
        if p.get('autor') else
        dict(ORG_MIN, url=D + '/sobre')
    )
    add('paginas/' + tpl + '.html', 'blog/' + p['slug'] + '.html', {
        'title': seo_title,
        'description': p['resumo'],
        'canonical': 'blog/' + p['slug'],
        'og_type': 'article',
        'og': page_og,
        'nav': 'blog',
        'cta_href': '../contato.html',
        'lastmod': p['data'],
        'schema': [
            {
                '@context': 'https://schema.org',
                '@type': 'BlogPosting',
                'headline': p['titulo'],
                'description': p['resumo'],
                'datePublished': p['data'],
                'dateModified': p['data'],
                'inLanguage': 'pt-BR',
                'author': post_author,
                'publisher': ORG_MIN,
                'mainEntityOfPage': D + '/blog/' + p['slug'],
                'image': post_img_url,
            },
            crumbs([('Conteúdo', 'blog'), (p['titulo'], 'blog/' + p['slug'])]),
        ],
    }, post=post)

# 7. Utilitárias
add('paginas/privacidade.html', 'politica-de-privacidade.html', {
    'title': 'Política de Privacidade (LGPD) | Base Jr.',
    'description': 'Como a Base Jr. trata dados pessoais em conformidade com a LGPD (Lei nº 13.709/2018).',
    'canonical': 'politica-de-privacidade',
    'schema': [crumbs([('Política de Privacidade', 'politica-de-privacidade')])],
})
add('paginas/obrigado.html', 'obrigado.html', {
    'title': 'Contato com a equipe | Base Jr.',
    'description': 'Situação do seu contato com a Base Jr.',
    'canonical': 'obrigado',
    'wa': 'Olá! Acabei de enviar minha solicitação pelo site da Base Jr. e gostaria de adiantar a conversa.',
    'noindex': True,
})
add('paginas/design_system.html', 'design-system.html', {
    'title': 'Design System 2027 | Base Jr.',
    'description': 'Referência viva do sistema visual da Base Jr.',
    'canonical': 'design-system',
    'noindex': True,
})
add('paginas/p404.html', '404.html', {
    'title': 'Página não encontrada | Base Jr.',
    'description': 'Página não encontrada no site da Base Jr.',
    'canonical': '404',
    'noindex': True,
})

for tpl, out, page, ctx in paginas:
    B = '../' * out.count('/')
    html = env.get_template(tpl).render(page=page, B=B, **ctx)
    caminho = os.path.join(SAIDA, out)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(html)

# Sitemap, robots e manifest
sm_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for _, _, pg, _ in paginas:
    if pg.get('noindex'):
        continue
    loc = f"{D}/{pg['canonical']}"
    if pg.get('lastmod'):
        sm_lines.append(f"  <url><loc>{loc}</loc><lastmod>{pg['lastmod']}</lastmod></url>")
    else:
        sm_lines.append(f"  <url><loc>{loc}</loc></url>")
sm_lines.append('</urlset>\n')
with open(os.path.join(SAIDA, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(sm_lines))

robots_txt = (
    f'User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n'
    if PRODUCAO else
    'User-agent: *\nDisallow: /\n'
)
with open(os.path.join(SAIDA, 'robots.txt'), 'w', encoding='utf-8') as f:
    f.write(robots_txt)

with open(os.path.join(SAIDA, 'site.webmanifest'), 'w', encoding='utf-8') as f:
    json.dump({
        'name': 'Base Jr. — Arquitetura e Engenharia',
        'short_name': 'Base Jr.',
        'icons': [
            {'src': 'assets/img/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
            {'src': 'assets/img/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
        ],
        'theme_color': '#DD4C07',
        'background_color': '#FFFFFF',
        'display': 'browser',
    }, f, ensure_ascii=False, indent=2)

print(f'Build 2027 concluído: {len(paginas)} páginas geradas em {os.path.abspath(SAIDA)} (PRODUCAO={PRODUCAO})')

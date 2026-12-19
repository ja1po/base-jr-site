"""Modelo novo de posicionamento (v8): tom de escritório, empresa júnior como vantagem.

Uso:  POSICIONAMENTO=senior NO_AVIF=1 python3 build.py /home/claude/site_senior

O que muda em relação ao modelo Júnior: a primeira tela fala do projeto, de quem assina e da
experiência (14 anos); ser empresa júnior aparece como o motivo do preço acessível, não como
ressalva. O que NÃO muda: a missão sem fins lucrativos continua clara na página inicial
("Por que a Base"), no Sobre e no rodapé, como pede o Google Ad Grants; ninguém é chamado de
arquiteto ou engenheiro sem ser; nenhum número novo é inventado.
"""
import conteudo as c

PILARES = [
    {'t': 'Preço acessível', 'd': 'Sem fins lucrativos: você paga o projeto, não a margem de lucro. O valor volta para a formação da equipe.'},
    {'t': 'Revisão profissional', 'd': 'Arq. Gabriel Munhoz (CAU) e Eng. Guilherme Lotito, da Resoluto Engenharia (CREA), revisam nossos projetos e assinam o registro de responsabilidade técnica (RRT ou ART) quando exigido.'},
    {'t': '14 anos de experiência', 'd': 'Mais de 150 projetos em Santa Maria, com um processo documentado e passado de equipe para equipe.'},
    {'t': 'Conhecimento da UFSM', 'd': 'Equipe dos cursos de Arquitetura e Urbanismo e de Engenharia Civil, com apoio de professores da universidade.'},
]

FAQ_PRECO = {'p': 'Por que o preço é mais acessível?',
             'r': '<p>A Base Jr é a empresa júnior de Arquitetura e Engenharia Civil da UFSM, uma associação sem fins lucrativos. O valor cobre o projeto e a formação da equipe, sem margem de lucro. A qualidade é garantida pela revisão de arquiteto e engenheiro parceiros.</p>'}

FAQ_RRT = {'p': 'O projeto sai com RRT ou ART?',
           'r': '<p>O RRT (Registro de Responsabilidade Técnica, no CAU) e a ART (Anotação de Responsabilidade Técnica, no CREA) registram quem responde tecnicamente pelo projeto. O projeto sai com um deles sempre que exige responsabilidade técnica, como na aprovação na Prefeitura, na regularização de imóvel e nos projetos elétrico e hidrossanitário. A proposta já diz se o seu projeto inclui RRT ou ART.</p>'}

SUB_CASA = 'Planta, imagens 3D e projeto para aprovação na Prefeitura, com preço mais acessível. Somos a empresa júnior de Arquitetura e Engenharia Civil da UFSM.'

# Projetos que não são da Base: ficam fora deste modelo (pedido da Base)
FORA = {'escritorio'}


def aplicar():
    c.PILARES[:] = PILARES
    for p in c.PROJETOS:  # sem jargão de pesquisa para o cliente
        if p.get('avaliacao', '').startswith('NPS 100'):
            p['avaliacao'] = 'Nota máxima na pesquisa de satisfação desta entrega'
    # sem marcador de dado faltante visível ao cliente (as frases voltam quando a Base definir valor e prazo)
    import re
    PH = r'<span class="ph">\[PLACEHOLDER:[^\]]*\]</span>'
    for sv in c.SERVICOS:
        for q in sv.get('faq', []):
            r = q['r']
            r = re.sub(r'\s*Projetos a partir de ' + PH + r'\.?', '', r)
            r = re.sub(r'O prazo médio é de ' + PH + r', contado a partir da aprovação do estudo preliminar\. Ele aparece por escrito na proposta\.',
                       'O prazo depende do tamanho da casa e conta a partir da aprovação do estudo preliminar. Ele vai por escrito na proposta.', r)
            r = re.sub(r'Em média ' + PH + r' por projeto, conforme o número de ambientes\. ', 'Depende do número de ambientes. ', r)
            r = re.sub(r'A nossa parte — levantamento e projeto — leva em média ' + PH + r'\. ', 'O prazo da nossa parte, levantamento e projeto, vai por escrito na proposta. ', r)
            assert 'class="ph"' not in r, r
            q['r'] = r
    c.FAQ_HOME_V4.insert(1, FAQ_PRECO)
    c.FAQ_HOME_V4.insert(2, FAQ_RRT)
    # v8.5: mesmas etapas da página inicial nos serviços de arquitetura; "O que você recebe" com 4 itens
    E1 = {'t': 'Diagnóstico e proposta', 'd': 'Entendemos o que você precisa e enviamos a proposta por escrito, com escopo, prazo e valor.'}
    E2 = {'t': 'Levantamento e modelagem', 'd': 'Medimos e modelamos o que existe, para projetar em cima da realidade.'}
    E3 = {'t': 'Projeto e imagens 3D', 'd': 'Você vê o resultado em 3D e aprova cada ajuste antes do projeto final.'}
    for sv in c.SERVICOS:
        if sv['slug'] == 'projeto-de-casa':
            sv['etapas'] = [E1, {'t': 'Levantamento e modelagem', 'd': 'Analisamos o terreno e as regras da Prefeitura e modelamos o volume da casa.'}, E3,
                            {'t': 'Aprovação na Prefeitura', 'd': 'Projeto legal com RRT ou ART e orientação para o protocolo.'}]
            sv['v4']['incluso'] = ['Análise do terreno e das regras da Prefeitura', 'Estudo de planta e volumetria', 'Imagens 3D da fachada e dos ambientes', 'Projeto legal para aprovação, com RRT ou ART']
        elif sv['slug'] == 'reforma-e-interiores':
            sv['etapas'] = [E1, E2, E3, sv['etapas'][-1]]
            sv['v4']['incluso'] = ['Medição do que existe hoje', 'Layout com opções de distribuição', 'Imagens 3D dos ambientes', 'Detalhamento de marcenaria, iluminação e materiais']
        elif sv['slug'] == 'projeto-comercial':
            sv['etapas'] = [E1, E2, E3, sv['etapas'][-1]]
            sv['v4']['incluso'] = ['Layout e fluxo de atendimento, estoque e equipe', 'Fachada e comunicação visual', 'Imagens 3D', 'Detalhamento de marcenaria, iluminação e revestimentos']
        elif sv['slug'] == 'regularizacao-de-imovel':
            sv['v4']['incluso'] = ['Análise da documentação do imóvel', 'Levantamento no local', 'Projeto de regularização com ART ou RRT', 'Protocolo e acompanhamento na Prefeitura']
        elif sv['slug'] == 'projeto-eletrico-e-hidrossanitario':
            sv['v4']['incluso'] = ['Quadro de cargas e circuitos', 'Pontos de tomada, iluminação, água e esgoto', 'Compatibilização com o projeto arquitetônico', 'Memorial, lista de materiais e ART']
    c.PROJETOS[:] = [p for p in c.PROJETOS if p['id'] not in FORA]
    for k in FORA:
        c.P.pop(k, None)
    c.CASOS[:] = [x for x in c.CASOS if x['projeto'] not in FORA]
    ruins = {i for k in FORA for i in c.IMG_PROJ if c.IMG_PROJ[i] == k} if isinstance(c.IMG_PROJ, dict) else set()
    c.DESTAQUES[:] = [d for d in c.DESTAQUES if d['img'] not in ruins]
    for s in c.SERVICOS:
        if s['v4'].get('galeria'):
            s['v4']['galeria'] = [g for g in s['v4']['galeria'] if g[0] not in ruins]
    for n in c.NAV:
        if n['id'] == 'sobre':
            n['label'] = 'Sobre nós'
    for s in c.SERVICOS:
        s['title'] = s['title'].replace(' – Empresa Júnior', '').replace(' (UFSM)', '')
        s['description'] = s['description'].replace('Feito por estudantes da UFSM com responsável técnico.', 'Empresa júnior da UFSM, com preço mais acessível.')
        if s['slug'] == 'projeto-de-casa':
            s['v4']['sub'] = SUB_CASA
            s['sub'] = s['sub'].replace('Estudantes de Arquitetura e Engenharia da UFSM desenvolvem o projeto, e um profissional habilitado assina a responsabilidade técnica.',
                                        'Cada projeto é revisado e assinado por um profissional habilitado.')
            for p in s.get('para_quem', []):
                if p['t'] == 'Quer qualidade com orçamento apertado':
                    p['t'] = 'Quer qualidade dentro do orçamento'
                    p['d'] = 'Empresa júnior sem fins lucrativos: proposta fechada por escrito e preço mais acessível.'


# v16: a Base vende dois serviços independentes — Projeto arquitetônico e Regularização.
# Nada no site deve sugerir que um complementa o outro.
GRUPOS = [
    {'id': 'projeto', 'nome': 'Projeto arquitetônico', 'desc': 'Para construir, reformar ou abrir um negócio',
     'slugs': ['projeto-de-casa', 'reforma-e-interiores', 'projeto-comercial']},
    {'id': 'regularizacao', 'nome': 'Regularização de imóvel', 'desc': 'Para o imóvel que já existe',
     'slugs': ['regularizacao-de-imovel']},
]
OCULTOS = {'projeto-eletrico-e-hidrossanitario'}  # página continua no ar, fora do menu e da home (confirmar com a Base)


def aplicar_v16():
    sv = c.SV
    r = sv['regularizacao-de-imovel']
    r['menu_desc'] = 'Para imóvel já construído'
    r['eyebrow'] = 'Regularização de imóvel'
    r['card'] = 'Para o imóvel que já existe: levantamento, projeto de regularização e responsável técnico, para vender, financiar ou fazer inventário.'
    r['variantes'] = {'aprovacao': 'Regularização de imóvel em Santa Maria', 'venda': 'Regularização de imóvel para vender ou financiar',
                      'ampliacao': 'Regularização de ampliação em Santa Maria', 'casa': 'Regularização de casa em Santa Maria'}
    sv['projeto-de-casa']['menu_desc'] = 'Casa nova, do estudo à aprovação'
    sv['reforma-e-interiores']['menu_desc'] = 'Cozinha, banheiro, sala ou apartamento'
    sv['projeto-comercial']['menu_desc'] = 'Loja, restaurante, escritório e fachada'
    # "Veja também" só dentro do mesmo serviço
    sv['projeto-de-casa']['rel'] = ['reforma-e-interiores', 'projeto-comercial']
    sv['reforma-e-interiores']['rel'] = ['projeto-de-casa', 'projeto-comercial']
    sv['projeto-comercial']['rel'] = ['reforma-e-interiores', 'projeto-de-casa']
    r['rel'] = []
    r['leia'] = None
    sv['projeto-eletrico-e-hidrossanitario']['rel'] = ['projeto-de-casa', 'reforma-e-interiores']
    for f in c.SERVICOS_FORM:
        if f['valor'] == 'regularizacao':
            f['titulo'] = 'Regularizar imóvel já construído'
        if f['valor'] == 'complementares':
            f['oculto'] = True
    FAQ_RRT['r'] = ('<p>O RRT (Registro de Responsabilidade Técnica, no CAU) e a ART (Anotação de Responsabilidade Técnica, no CREA) '
                    'registram quem responde tecnicamente pelo trabalho. Ele acompanha o projeto sempre que é exigido, como no projeto para aprovação '
                    'na Prefeitura ou na regularização de um imóvel. A proposta já diz se o seu caso inclui RRT ou ART.</p>')
    for q in c.FAQ_HOME + c.FAQ_HOME_V4:
        if q['p'] == 'Vocês executam obras?':
            q['r'] = '<p>Não. Fazemos dois serviços: projeto arquitetônico e regularização de imóveis. Com o projeto em mãos, você contrata a obra com mais segurança.</p>'


# v22: menos texto para ler (pesquisa de leitura na web: as pessoas escaneiam, leem ~20% das palavras;
# texto conciso + escaneável + objetivo rende +124% de usabilidade). Regras: metade das palavras,
# o título diz o essencial, frases curtas, listas de até 5 itens, detalhe fica nas perguntas (fechadas).
# Nada novo é afirmado: só se corta e se reescreve o que já estava no site.
def aplicar_v22():
    sv = c.SV
    c.PILARES[:] = [
        {'t': 'Sem fins lucrativos', 'd': 'O valor volta para a formação da equipe.'},
        {'t': 'Revisão profissional', 'd': 'Arquiteto (CAU) e engenheiro (CREA) parceiros assinam quando exigido.'},
        {'t': 'Equipe da UFSM', 'd': 'Arquitetura e Engenharia Civil, com apoio de professores.'},
    ]
    P1 = {'t': 'Proposta por escrito', 'd': 'Escopo, prazo e valor, sem custo.'}
    MED = {'t': 'Medição do espaço', 'd': 'Medimos e modelamos o que já existe.'}
    APR = 'Você aprova cada ajuste antes do projeto final.'
    casa = sv['projeto-de-casa']
    casa['v4']['sub'] = 'Da planta à aprovação na Prefeitura, com preço mais acessível.'
    casa['v4']['bullets'] = ['Planta e imagens 3D antes da obra', 'Projeto pronto para a Prefeitura', 'RRT ou ART quando o projeto exige']
    casa['etapas'] = [P1, {'t': 'Terreno e regras da Prefeitura', 'd': 'Analisamos o lote e o que pode ser construído.'},
                      {'t': 'Planta e imagens 3D', 'd': APR}, {'t': 'Projeto para aprovação', 'd': 'Com RRT ou ART e orientação para o protocolo.'}]
    ref = sv['reforma-e-interiores']
    ref['v4']['sub'] = 'Layout, marcenaria e iluminação definidos antes da obra, para evitar retrabalho.'
    ref['v4']['bullets'] = ['Imagens 3D e lista de materiais', 'Marcenaria e iluminação sob medida', 'Plano de reforma para o condomínio, com ART ou RRT']
    ref['etapas'] = [P1, MED, {'t': 'Layout e imagens 3D', 'd': APR}, {'t': 'Detalhamento', 'd': 'Marcenaria, iluminação e materiais para orçar e executar.'}]
    com = sv['projeto-comercial']
    com['v4']['sub'] = 'Fachada e interiores que atraem clientes e organizam a operação.'
    com['v4']['bullets'] = ['Fachada com a identidade da marca', 'Layout para o cliente e para a equipe', 'Imagens 3D antes da obra']
    com['etapas'] = [P1, MED, {'t': 'Layout, fachada e 3D', 'd': APR}, {'t': 'Detalhamento', 'd': 'Marcenaria, iluminação e revestimentos para executar.'}]
    reg = sv['regularizacao-de-imovel']
    reg['v4']['sub'] = 'Projeto de regularização com responsável técnico, para vender, financiar ou fazer inventário.'
    reg['v4']['bullets'] = ['Levantamento no local', 'Responsável técnico com ART ou RRT', 'Acompanhamento das exigências até a aprovação']
    reg['etapas'] = [{'t': 'Análise gratuita', 'd': 'Você envia os documentos e explicamos o caminho.'},
                     {'t': 'Levantamento', 'd': 'Medimos o imóvel e conferimos as regras.'},
                     {'t': 'Projeto com ART ou RRT', 'd': 'Projeto de regularização com responsável técnico.'},
                     {'t': 'Aprovação', 'd': 'Protocolo e respostas às exigências.'}]
    ele = sv['projeto-eletrico-e-hidrossanitario']
    ele['v4']['sub'] = 'Projetos elétrico e hidrossanitário conforme as normas da ABNT, com ART de engenheiro.'
    # perguntas: até 5 por página (6 em reforma), as que mais pesam na decisão
    manter = {
        'projeto-de-casa': ['Quanto custa um projeto de casa?', 'Se o projeto é feito por estudantes, quem é o responsável técnico?',
                            'O projeto já sai pronto para aprovar na Prefeitura?', 'Em quanto tempo o projeto fica pronto?',
                            'Por que o preço é mais acessível que o de um escritório?'],
        'reforma-e-interiores': ['Preciso de projeto para reformar?', 'Dá para fazer só um ambiente?', 'Vocês executam a obra?',
                                 'Quanto custa um projeto de interiores?', 'Quanto tempo leva?', 'Por que o preço é mais acessível que o de um escritório?'],
        'projeto-comercial': ['Vocês fazem projeto para sala comercial pequena?', 'Dá para fazer a obra por etapas?',
                              'Preciso de aprovação na Prefeitura para reformar minha loja?', 'Quanto custa?',
                              'Por que o preço é mais acessível que o de um escritório?'],
        'regularizacao-de-imovel': ['Quanto custa regularizar um imóvel em Santa Maria?', 'Quanto tempo demora?',
                                    'Meu imóvel não segue todas as regras. Dá para regularizar?', 'Quais documentos eu preciso?',
                                    'Por que o preço é mais acessível que o de um escritório?'],
    }
    for slug, qs in manter.items():
        por_p = {q['p']: q for q in sv[slug]['faq']}
        falta = [q for q in qs if q not in por_p]
        assert not falta, (slug, falta)
        sv[slug]['faq'] = [por_p[q] for q in qs]
    ele['faq'] = ele['faq'][:5]


def aplicar_v27():
    """v27: sai o "orçamento gratuito"; a conversa com a equipe continua."""
    import re
    trocas = [
        (r' Orçamento grátis em 24h\.', ' Resposta em até 24h úteis.'),
        (r' Orçamento grátis\.', ''),
        (r'Orçamento gratuito, com escopo, prazo e valor por escrito', 'Proposta com escopo, prazo e valor por escrito'),
        (r'o orçamento é personalizado e gratuito:', 'o orçamento é personalizado:'),
        (r' O orçamento é gratuito e sem compromisso\.', ''),
        (r' O orçamento é gratuito\.', ''),
        (r'Análise gratuita', 'Análise do caso'),
        (r'Gratuito\.', ''),
    ]
    def fix(o):
        if isinstance(o, dict):
            for k in list(o): o[k] = fix(o[k])
            return o
        if isinstance(o, list):
            for i in range(len(o)): o[i] = fix(o[i])
            return o
        if isinstance(o, str):
            for a, b in trocas: o = re.sub(a, b, o)
            return o.strip() if o.endswith(' ') else o
        return o
    fix(c.SV)

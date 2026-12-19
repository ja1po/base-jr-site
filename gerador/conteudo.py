# -*- coding: utf-8 -*-
"""Conteúdo do site da Base Jr.
Edite textos, números e links aqui e rode:  python3 build.py
Itens marcados com [PLACEHOLDER] precisam de dado real antes de publicar."""

SITE = {
    'dominio': 'https://basejr.com.br',
    'whatsapp': '5555981003212',
    'whatsapp_fmt': '(55) 98100-3212',
    'telefone': '+5555981003212',
    'email': 'contato@basejr.com.br',
    'endereco_curto': 'UFSM · Centro de Tecnologia, sala 229 · Av. Roraima, 1000 – Camobi',
    'cep': '97105-900',
    'instagram': 'https://www.instagram.com/oficialbasejr/',
    'linkedin': 'https://www.linkedin.com/company/base-jr/',
    'facebook': 'https://www.facebook.com/profile.php?id=61552840974114',
    # Google Tag Manager: troque pelo container real (o site atual usa GTM-WZJRVBD)
    'gtm': 'GTM-XXXXXXX',
    # Endpoint do formulário (Formspree, Web3Forms, Google Apps Script...). Vazio = modo protótipo.
    'form_endpoint': '',
    'wa_padrao': 'Olá! Vim pelo site da Base Jr e quero saber mais sobre os projetos.',
    'stats': {'projetos': '150+', 'anos': '14 anos', 'academicos': '200+', 'estudantes_ano': '50+', 'nps': '100'},
    # CUB-RS — atualizar todo mês (Sinduscon-RS publica no 1º dia útil)
    'cub': {
        'mes': 'novembro de 2026', 'publicado': '01/12/2026',
        'fonte': 'Sinduscon-RS, NBR 12.721/2006', 'url': 'https://sinduscon-rs.com.br/cub-rs/',
        'R1B': 2599.87, 'R1N': 3491.98, 'R1A': 4716.64,
        # v27: tabela usada pela calculadora "Quanto custa construir em Santa Maria?"
        # Valores R$/m², sem desoneração. Atualize junto com os R1 acima.
        'tab': {'R1-B': 2599.87, 'R1-N': 3491.98, 'R1-A': 4716.64,
                'R8-B': 2357.06, 'R8-N': 2985.45, 'R8-A': 3840.67,
                'R16-N': 2930.39, 'R16-A': 3919.65,
                'CSL8-N': 2960.96, 'CSL16-N': 4001.66, 'GI': 1421.94},
        # Variação em 12 meses (nov/2025 a nov/2026), em %. Códigos sem série usam a do R8-N (o CUB-RS de referência).
        'var12': {'R1-B': 7.29, 'R1-N': 9.42, 'R1-A': 10.52, 'R8-N': 9.88, 'R8-A': 10.71, 'padrao': 'R8-N'},
        # SINAPI (IBGE/Caixa): custo médio do m² no RS, só para comparação
        'sinapi': {'mes': 'novembro de 2026', 'valor': 2091.05, 'regime': 'sem desoneração', 'fonte': 'IBGE e da Caixa',
                   'url': 'https://www.ibge.gov.br/estatisticas/economicas/precos-e-custos/9270-sistema-nacional-de-pesquisa-de-custos-e-indices-da-construcao-civil.html'},
    },
}

NAV = [
    {'id': 'portfolio', 'label': 'Portfólio', 'href': 'portfolio.html'},
    {'id': 'sobre', 'label': 'Sobre', 'href': 'sobre.html'},
    {'id': 'blog', 'label': 'Blog', 'href': 'blog.html'},
]

# Opções da etapa 1 do formulário (valor = id do serviço)
SERVICOS_FORM = [
    {'valor': 'projeto-de-casa', 'label': 'Projeto de casa', 'titulo': 'Projeto de casa nova', 'icone': 'house'},
    {'valor': 'reforma-interiores', 'label': 'Reforma e interiores', 'titulo': 'Reforma ou interiores', 'icone': 'roller'},
    {'valor': 'projeto-comercial', 'label': 'Projeto comercial', 'titulo': 'Loja, restaurante ou escritório', 'icone': 'store'},
    {'valor': 'regularizacao', 'label': 'Regularização de imóvel', 'titulo': 'Regularizar ou aprovar imóvel', 'icone': 'doc'},
    {'valor': 'complementares', 'label': 'Projeto elétrico ou hidrossanitário', 'titulo': 'Elétrico ou hidros\u00adsanitário', 'icone': 'bolt'},
    {'valor': 'outro', 'label': 'Outro / ainda não sei', 'titulo': 'Outro ou ainda não sei', 'icone': 'ruler'},
]

DEPOIMENTOS = {
    'pedro': {'nome': 'Pedro Henrique Silveira', 'iniciais': 'PH', 'servico': 'Cliente de projeto residencial',
              'texto': 'O atendimento foi excepcional! A equipe demonstrou muita dedicação e competência no meu projeto. Desde o primeiro contato, senti que o meu sonho estava se transformando em realidade. Fiquei extremamente satisfeito com o resultado alcançado e com a qualidade da entrega.'},
    'eloes': {'nome': 'Eloês Nunes', 'iniciais': 'EN', 'servico': 'Cliente de arquitetura comercial',
              'texto': 'Não tem como não se apaixonar. Desde o primeiro contato, todos foram de muitas emoções: cada palavra, cada desejo foram se transformando e, aos poucos, o projeto tomando forma além do esperado.'},
    'gabriel': {'nome': 'Gabriel Ferreira', 'iniciais': 'GF', 'servico': 'Cliente de projeto elétrico',
                'texto': 'Fui muito bem atendido pelo pessoal, que trabalhou com muita dedicação, competência e qualidade. Fiquei muito satisfeito com o resultado que nós alcançamos.'},
}

# ---------------- PROJETOS (portfólio) ----------------
PROJETOS = [
    {'id': 'amabile', 'titulo': 'Projeto Amabile — área gourmet', 'cat': 'residencial', 'label': 'Residencial', 'vclass': '',
     'imgs': ['amabile-area-gourmet', 'amabile-cozinha-churrasqueira'],
     'alts': ['Área gourmet com ilha em madeira, banquetas e cozinha integrada — Projeto Amabile',
              'Churrasqueira revestida em pedra, bancada e banquetas na área gourmet do Projeto Amabile'],
     'resumo': 'Área gourmet para receber a família: churrasqueira e pia no fluxo de quem cozinha, marcenaria sob medida e muita luz natural.',
     'tags': ['Residencial', 'Área gourmet', 'Marcenaria']},
    {'id': 'sandra-carlos', 'titulo': 'Residência Sandra e Carlos', 'cat': 'residencial', 'label': 'Residencial', 'vclass': 'vlabel--escuro',
     'imgs': ['casa-sandra-carlos-fachada'],
     'alts': ['Fachada de sobrado com pedra, madeira e varanda no pavimento superior — Residência Sandra e Carlos'],
     'resumo': 'Sobrado com fachada em pedra e madeira, varanda no pavimento superior e garagem coberta.',
     'tags': ['Residencial', 'Projeto de casa', 'Fachada']},
    {'id': 'cozinha', 'titulo': 'Reforma de cozinha', 'cat': 'reforma', 'label': 'Reforma', 'vclass': 'vlabel--petroleo',
     'imgs': ['cozinha-reforma-depois-1', 'cozinha-reforma-depois-2'],
     'alts': ['Cozinha reformada com ilha, banquetas brancas e armários do piso ao teto',
              'Cozinha reformada em L com armários claros, coifa e bancada em pedra'],
     'resumo': 'Armários do piso ao teto e ilha para refeições: a cozinha ganhou muito mais espaço de armazenamento.',
     'tags': ['Reforma', 'Cozinha', 'Interiores']},
    {'id': 'interiores', 'titulo': 'Interiores — sala, cozinha e banheiros', 'cat': 'reforma', 'label': 'Interiores', 'vclass': '',
     'imgs': ['interiores-sala-jantar', 'interiores-cozinha', 'interiores-banheiro-1', 'interiores-banheiro-2'],
     'alts': ['Sala de estar e jantar integradas com painel de TV em madeira e iluminação pendente',
              'Cozinha em L com armários em madeira e branco e trilho de iluminação',
              'Banheiro com espelho redondo, painel ripado e bancada preta',
              'Banheiro claro com bancada branca, espelho iluminado e box de vidro'],
     'resumo': 'Organização de cada ambiente, marcenaria sob medida e paleta neutra com madeira para um apartamento aconchegante.',
     'tags': ['Interiores', 'Marcenaria', 'Iluminação']},
    {'id': 'quarto', 'titulo': 'Quarto infantil', 'cat': 'reforma', 'label': 'Depois', 'vclass': 'vlabel--depois',
     'imgs': ['quarto-infantil-depois', 'quarto-infantil-antes'],
     'alts': ['Quarto infantil depois do projeto: cama com nichos, prateleiras e luminárias de nuvem',
              'Quarto infantil antes do projeto, em preto e branco: sofá-cama e móveis soltos'],
     'resumo': 'Do quarto improvisado a um espaço lúdico e organizado: cama com nichos, prateleiras e iluminação pensada para a criança.',
     'tags': ['Interiores', 'Antes e depois']},
    {'id': 'integrado', 'titulo': 'Cozinha e jantar integrados', 'cat': 'residencial reforma', 'label': 'Residencial', 'vclass': '',
     'imgs': ['residencial-cozinha-jantar', 'residencial-sala-jantar'],
     'alts': ['Cozinha integrada com tijolo aparente, horta vertical e marcenaria verde',
              'Sala de jantar integrada com mesa de madeira e cadeiras clássicas'],
     'resumo': 'Ambientes integrados com tijolo aparente, horta vertical e marcenaria colorida para uma casa com personalidade.',
     'tags': ['Residencial', 'Interiores']},
    {'id': 'serve-bem', 'titulo': 'Lancheria Serve Bem', 'cat': 'comercial', 'label': 'Comercial', 'vclass': 'vlabel--escuro',
     'imgs': ['serve-bem-fachada', 'serve-bem-salao'],
     'alts': ['Fachada noturna da Lancheria Serve Bem com pérgola, mesas externas e iluminação',
              'Salão da Lancheria Serve Bem com cadeiras amarelas, letreiro em neon e parede com a marca'],
     'resumo': 'Fachada aberta para a rua, mesas na calçada e um salão com a identidade da marca.',
     'tags': ['Comercial', 'Fachada', 'Restaurante']},
    {'id': 'escritorio', 'titulo': 'Escritório corporativo', 'cat': 'comercial', 'label': 'Comercial', 'vclass': 'vlabel--escuro',
     'imgs': ['escritorio-depois-1', 'escritorio-depois-2', 'escritorio-antes'],
     'alts': ['Escritório depois do projeto: estações de trabalho com cadeiras laranja e armários sob medida',
              'Escritório depois do projeto: bancadas centrais, armários brancos e luminárias lineares',
              'Escritório antes do projeto, em preto e branco: mesas antigas espalhadas pela sala'],
     'resumo': 'Layout reorganizado, armários sob medida e a cor da marca aplicada em detalhes para um escritório mais produtivo.',
     'tags': ['Comercial', 'Escritório', 'Antes e depois']},
    {'id': 'sibrama', 'titulo': 'Sibrama — fachada de loja', 'cat': 'comercial', 'label': 'Comercial', 'vclass': 'vlabel--escuro',
     'imgs': ['sibrama-depois', 'sibrama-antes'],
     'alts': ['Fachada noturna da loja Sibrama depois do projeto, com iluminação nas vitrines e a cor roxa da marca',
              'Fachada da loja Sibrama antes do projeto, em preto e branco, com toldo e letreiro antigos'],
     'resumo': 'Esquina valorizada: vitrines iluminadas, letreiro novo e a cor da marca em toda a fachada.',
     'tags': ['Comercial', 'Fachada', 'Antes e depois']},
    {'id': 'queijo-e-carne', 'titulo': 'Queijo e Carne — hamburgueria', 'cat': 'comercial', 'label': 'Comercial', 'vclass': 'vlabel--escuro',
     'imgs': ['queijo-e-carne-fachada'],
     'alts': ['Fachada da hamburgueria Queijo e Carne com estrutura metálica amarela, balcão com banquetas e letreiro'],
     'resumo': 'Ponto de delivery que virou vitrine: estrutura metálica na cor da marca, balcão com banquetas e letreiro iluminado.',
     'tags': ['Comercial', 'Fachada', 'Restaurante']},
]
P = {p['id']: p for p in PROJETOS}

CASOS = [
    {'projeto': 'sibrama', 'titulo': 'Sibrama: uma esquina que agora chama atenção à noite',
     'problema': 'Fachada apagada, com toldo e letreiro antigos que escondiam as vitrines de uma loja em esquina movimentada.',
     'solucao': 'Nova fachada com iluminação embutida, vitrines limpas e a cor roxa da marca no letreiro e nos detalhes.',
     'resultado': 'Uma loja que se destaca na esquina, de dia e à noite. ',
     'resultado_ph': 'resultado ou depoimento do cliente',
     'validar': 'Confirmar autorização da Sibrama; pessoas e placas da foto antes foram desfocadas.'},
    {'projeto': 'cozinha', 'titulo': 'Cozinha reformada: o espaço que faltava estava nas paredes',
     'problema': 'Faltava lugar para guardar as coisas, e os moradores não sabiam como distribuir móveis e eletrodomésticos. O desejo: uma cozinha moderna e clean.',
     'solucao': 'Aproveitamos as paredes livres para armários do piso ao teto, reorganizamos os equipamentos e criamos uma ilha com bancada para refeições rápidas.',
     'resultado': 'Muito mais espaço de armazenamento e uma cozinha integrada, clara e fácil de limpar. A família ainda teve desconto em loja parceira indicada pela equipe.',
     'validar': 'Confirmar nome/autorização do cliente e o desconto em loja parceira citado no portfólio 2026.'},
    {'projeto': 'serve-bem', 'titulo': 'Lancheria Serve Bem: da porta de enrolar à vitrine da rua',
     'problema': 'O ponto ficava fechado por portas de enrolar, sem destaque na rua e sem nada que mostrasse a marca a quem passava.',
     'solucao': 'Fachada aberta com pérgola e iluminação, mesas na calçada e um salão com as cores da marca, letreiro em neon e iluminação aconchegante.',
     'resultado': 'Uma lancheria que se vê da esquina e convida a entrar. ',
     'resultado_ph': 'dado de resultado do cliente (ex.: movimento após a reforma)',
     'validar': 'Pedir ao cliente um dado ou depoimento de resultado.'},
    {'projeto': 'escritorio', 'titulo': 'Escritório: layout que organiza a equipe',
     'problema': 'Sala ampla, mas com mobiliário antigo, mesas espalhadas e nenhuma identidade visual.',
     'solucao': 'Estações de trabalho agrupadas, armários sob medida, apoio de copa e a cor da marca aplicada em cadeiras e detalhes.',
     'resultado': 'Um ambiente mais organizado e com a cara da empresa. ',
     'resultado_ph': 'resultado/feedback do cliente e nome do projeto, se autorizado',
     'validar': 'Confirmar nome do cliente e se a foto “antes” pode ser publicada (pessoa desfocada).'},
]

# ---------------- SERVIÇOS / LANDING PAGES ----------------
MISSAO_FAQ = {'p': 'Por que o preço é mais acessível que o de um escritório?',
              'r': '<p>A Base Jr é uma associação sem fins lucrativos. Não distribuímos lucro: a receita dos projetos é revertida para a formação dos estudantes, como determina a Lei 13.267/2016. Por isso o preço é mais acessível — e a qualidade é garantida pela revisão e pela responsabilidade técnica de profissionais habilitados.</p>'}

SERVICOS = [
 {
  'slug': 'projeto-de-casa', 'valor': 'projeto-de-casa', 'icone': 'house',
  'menu': 'Projeto de casa', 'menu_desc': 'Projeto arquitetônico do estudo à aprovação',
  'card': 'Projeto arquitetônico da sua casa: planta, imagens 3D e projeto para aprovação na Prefeitura.',
  'title': 'Projeto de Casa em Santa Maria | Base Jr – Empresa Júnior',
  'description': 'Projeto arquitetônico da sua casa em Santa Maria, do estudo à aprovação na Prefeitura. Feito por estudantes da UFSM com responsável técnico. Orçamento grátis.',
  'eyebrow': 'Arquitetura residencial',
  'h1': 'Projeto de casa em Santa Maria',
  'variantes': {'arquitetonico': 'Projeto arquitetônico residencial em Santa Maria', 'sobrado': 'Projeto de sobrado em Santa Maria',
                'casa-terrea': 'Projeto de casa térrea em Santa Maria', 'planta': 'Planta de casa sob medida em Santa Maria'},
  'sub': 'Planejamos sua casa do jeito que sua família vive — com conforto, bom aproveitamento do terreno e um orçamento realista. Estudantes de Arquitetura e Engenharia da UFSM desenvolvem o projeto, e um profissional habilitado assina a responsabilidade técnica.',
  'bullets': ['Planta, fachada e imagens 3D para você ver a casa antes da obra', 'Projeto legal pronto para aprovação na Prefeitura de Santa Maria', 'Orçamento gratuito, com escopo, prazo e valor por escrito'],
  'hero_img': 'casa-sandra-carlos-fachada', 'hero_alt': 'Fachada de sobrado projetado pela Base Jr, com pedra, madeira e varanda',
  'prazo': 'prazo médio, ex.: 45 a 60 dias', 'investimento': 'valor “a partir de”, se aprovado',
  'para_quem': [
    {'t': 'Vai construir a primeira casa', 'd': 'Você tem o terreno (ou está escolhendo) e quer acertar desde o início: tamanho dos ambientes, posição do sol, custo da obra.'},
    {'t': 'Precisa do projeto para financiar', 'd': 'Financiamento de construção costuma exigir projeto aprovado e responsável técnico. Entregamos a documentação técnica do projeto.'},
    {'t': 'Quer qualidade com orçamento apertado', 'd': 'Como somos uma associação sem fins lucrativos, o preço é mais acessível, sem abrir mão da revisão profissional.'}],
  'incluso': ['Reunião de briefing (no CT/UFSM ou online) para entender sua rotina, gostos e orçamento',
              'Análise do terreno e das regras municipais (recuos, taxa de ocupação, altura)',
              'Estudo preliminar: planta baixa, setorização e volumetria',
              'Imagens 3D da fachada e dos principais ambientes',
              'Rodadas de ajustes até a versão final',
              'Projeto legal para aprovação na Prefeitura (plantas, cortes, fachadas, situação e localização)',
              'Responsabilidade técnica (RRT/ART) assinada por profissional habilitado',
              'Orientação sobre os projetos complementares necessários'],
  'incluso_validar': 'Confirmar com a diretoria de projetos o escopo padrão (nº de revisões, 3D incluso, protocolo na Prefeitura).',
  'etapas': [{'t': 'Conversa e proposta', 'd': 'Entendemos o que você precisa e enviamos escopo, prazo e valor. Gratuito.'},
             {'t': 'Estudo e 3D', 'd': 'Planta e imagens 3D para você visualizar a casa e pedir ajustes.'},
             {'t': 'Projeto final', 'd': 'Detalhamos o projeto aprovado por você, com revisão profissional.'},
             {'t': 'Aprovação e entrega', 'd': 'Projeto legal com RRT/ART e orientação para o protocolo na Prefeitura.'}],
  'projetos': ['sandra-carlos', 'amabile', 'integrado'], 'depoimento': 'pedro',
  'faq': [
    {'p': 'Quanto custa um projeto de casa?', 'r': '<p>Depende da área, da complexidade e do que entra no escopo (imagens 3D, aprovação, complementares). Por isso o orçamento é personalizado e gratuito: você descreve a casa e recebe a proposta com valor e prazo por escrito. Projetos a partir de <span class="ph">[PLACEHOLDER: valor de referência]</span>.</p>'},
    {'p': 'Se o projeto é feito por estudantes, quem é o responsável técnico?', 'r': '<p>Todo projeto é desenvolvido por estudantes de Arquitetura e Engenharia Civil da UFSM e revisado por profissionais habilitados parceiros — arquiteto e engenheiro —, que assinam a responsabilidade técnica (RRT ou ART). É o modelo previsto na Lei das Empresas Juniores (Lei 13.267/2016).</p>'},
    {'p': 'O projeto já sai pronto para aprovar na Prefeitura?', 'r': '<p>Sim. Entregamos o projeto legal no formato exigido pela Prefeitura de Santa Maria e orientamos o protocolo. As taxas municipais e o tempo de análise da Prefeitura não dependem da Base Jr.</p>'},
    {'p': 'Em quanto tempo o projeto fica pronto?', 'r': '<p>O prazo médio é de <span class="ph">[PLACEHOLDER: prazo médio]</span>, contado a partir da aprovação do estudo preliminar. Ele aparece por escrito na proposta.</p>'},
    {'p': 'Vocês fazem os projetos elétrico e hidrossanitário também?', 'r': '<p>Sim, podemos fazer os dois junto com o arquitetônico — assim tudo fica compatível e você evita surpresas na obra. <a href="projeto-eletrico-e-hidrossanitario.html">Veja os projetos complementares</a>.</p>'},
    {'p': 'Atendem fora de Santa Maria?', 'r': '<p>Atendemos Santa Maria e cidades da região central do RS. As reuniões podem ser online; visitas fora de Santa Maria são combinadas na proposta.</p>'},
    MISSAO_FAQ],
  'wa': 'Olá! Vim pela página de Projeto de casa no site da Base Jr e quero um orçamento.',
  'og': 'projeto-de-casa',
 },
 {
  'slug': 'reforma-e-interiores', 'valor': 'reforma-interiores', 'icone': 'roller',
  'menu': 'Reforma e interiores', 'menu_desc': 'Cozinha, banheiro, sala e apartamento',
  'card': 'Projeto de reforma e de interiores: layout, marcenaria, iluminação e plano de reforma para condomínio.',
  'title': 'Projeto de Reforma e Interiores em Santa Maria | Base Jr',
  'description': 'Projeto de reforma e de interiores em Santa Maria: cozinha, banheiro, sala e apartamento. Plano de reforma com ART/RRT para condomínio. Orçamento grátis.',
  'eyebrow': 'Reforma e interiores',
  'h1': 'Projeto de reforma em Santa Maria',
  'variantes': {'interiores': 'Projeto de interiores em Santa Maria', 'cozinha': 'Projeto de reforma de cozinha em Santa Maria',
                'banheiro': 'Projeto de reforma de banheiro em Santa Maria', 'apartamento': 'Projeto de reforma de apartamento em Santa Maria',
                'plano-de-reforma': 'Plano de reforma para apartamento em Santa Maria'},
  'sub': 'Antes de quebrar a primeira parede, planeje. Desenhamos a reforma da sua cozinha, banheiro, sala ou do apartamento inteiro — com layout, marcenaria, iluminação e materiais definidos — para você investir no que importa e evitar retrabalho.',
  'bullets': ['Layout, marcenaria e iluminação pensados para o seu espaço', 'Imagens 3D e lista de materiais para orçar com fornecedores', 'Plano de reforma com ART/RRT quando o condomínio exige (NBR 16280)'],
  'hero_img': 'interiores-sala-jantar', 'hero_alt': 'Sala de estar e jantar integradas, com painel de madeira e iluminação pendente, projetadas pela Base Jr',
  'prazo': 'prazo médio por ambiente', 'investimento': 'valor “a partir de” por ambiente, se aprovado',
  'para_quem': [
    {'t': 'Cozinha ou banheiro que não funciona', 'd': 'Falta armário, a circulação é apertada ou a bancada não dá conta. Redesenhamos para o seu jeito de usar.'},
    {'t': 'Apartamento novo ou usado', 'd': 'Quer personalizar, integrar ambientes ou trocar acabamentos — e precisa apresentar o plano de reforma ao síndico.'},
    {'t': 'Reforma com teto de gastos', 'd': 'Você tem um valor máximo e quer saber onde investir para ter o maior impacto no dia a dia.'}],
  'incluso': ['Conversa inicial e medição do espaço', 'Levantamento do que existe hoje (paredes, pontos elétricos e hidráulicos)',
              'Estudo de layout com opções de distribuição', 'Imagens 3D dos ambientes',
              'Detalhamento de marcenaria para orçar com marceneiros', 'Projeto de iluminação e paginação de pisos e revestimentos',
              'Lista de materiais e acabamentos', 'Plano de reforma com ART/RRT para condomínio, quando necessário'],
  'incluso_validar': 'Confirmar escopo padrão de interiores e se o plano de reforma (NBR 16280) é oferecido com o engenheiro parceiro.',
  'etapas': [{'t': 'Conversa e medição', 'd': 'Visitamos o espaço, entendemos a rotina e enviamos a proposta.'},
             {'t': 'Layout e 3D', 'd': 'Você compara opções de layout e vê os ambientes em 3D.'},
             {'t': 'Detalhamento', 'd': 'Marcenaria, iluminação, pisos e materiais definidos em projeto.'},
             {'t': 'Entrega', 'd': 'Projeto completo para orçar com fornecedores e executar com segurança.'}],
  'projetos': ['cozinha', 'interiores', 'quarto'], 'depoimento': 'pedro',
  'faq': [
    {'p': 'Preciso de projeto para reformar?', 'r': '<p>Para pintar ou trocar um piso sem mexer em paredes e instalações, nem sempre. Mas se a reforma altera paredes, instalações elétricas ou hidráulicas — ou acontece em apartamento —, o projeto evita erros caros. Em condomínios, a norma ABNT NBR 16280 exige um plano de reforma com responsável técnico (ART ou RRT) antes de a obra começar.</p>'},
    {'p': 'O que é o plano de reforma da NBR 16280?', 'r': '<p>É o documento que descreve o que será feito na unidade, quem é o responsável técnico e como a obra vai preservar a segurança do prédio. O morador entrega o plano ao síndico antes de começar. Elaboramos o plano com a ART/RRT de um profissional habilitado.</p>'},
    {'p': 'Vocês executam a obra?', 'r': '<p>Não. Fazemos o projeto e o detalhamento. Com ele, você consegue pedir orçamentos a marceneiros e empreiteiros comparando propostas iguais — e sabe exatamente o que está contratando.</p>'},
    {'p': 'Dá para fazer só um ambiente?', 'r': '<p>Sim. Muitos clientes começam pela cozinha ou pelo banheiro. O orçamento é feito de acordo com os ambientes e o nível de detalhe de que você precisa.</p>'},
    {'p': 'Quanto custa um projeto de interiores?', 'r': '<p>Depende do número de ambientes e do detalhamento. Projetos a partir de <span class="ph">[PLACEHOLDER: valor de referência]</span>. O orçamento é gratuito e sem compromisso.</p>'},
    {'p': 'Quanto tempo leva?', 'r': '<p>Em média <span class="ph">[PLACEHOLDER: prazo médio]</span> por projeto, conforme o número de ambientes. O prazo vai por escrito na proposta.</p>'},
    MISSAO_FAQ],
  'wa': 'Olá! Vim pela página de Reforma e interiores no site da Base Jr e quero um orçamento.',
  'og': 'reforma-e-interiores',
 },
 {
  'slug': 'projeto-comercial', 'valor': 'projeto-comercial', 'icone': 'store',
  'menu': 'Projeto comercial', 'menu_desc': 'Loja, restaurante, escritório e fachada',
  'card': 'Fachada e interiores de lojas, restaurantes, consultórios e escritórios que atraem clientes.',
  'title': 'Projeto de Arquitetura Comercial em Santa Maria | Base Jr',
  'description': 'Projeto de fachada e interiores para loja, restaurante, consultório e escritório em Santa Maria. Espaço que atrai clientes e ajuda a equipe. Orçamento grátis.',
  'eyebrow': 'Arquitetura comercial',
  'h1': 'Projeto de arquitetura comercial em Santa Maria',
  'variantes': {'loja': 'Projeto de loja em Santa Maria', 'fachada': 'Projeto de fachada comercial em Santa Maria',
                'restaurante': 'Projeto de restaurante e lancheria em Santa Maria', 'escritorio': 'Projeto de escritório em Santa Maria',
                'consultorio': 'Projeto de consultório em Santa Maria'},
  'sub': 'Seu espaço também vende. Projetamos fachadas e interiores de lojas, restaurantes, escritórios e consultórios para atrair clientes, organizar a operação e caber no orçamento de quem está crescendo.',
  'bullets': ['Fachada e ambientes com a identidade da sua marca', 'Layout pensado para o fluxo de clientes e para a equipe', 'Imagens 3D para decidir com sócios e fornecedores antes da obra'],
  'hero_img': 'serve-bem-salao', 'hero_alt': 'Salão da Lancheria Serve Bem projetado pela Base Jr, com cadeiras amarelas e letreiro em neon',
  'prazo': 'prazo médio', 'investimento': 'valor “a partir de”, se aprovado',
  'para_quem': [
    {'t': 'Vai abrir o primeiro ponto', 'd': 'Precisa transformar uma sala ou loja vazia em um espaço que funcione e venda desde o primeiro dia.'},
    {'t': 'Quer renovar o negócio', 'd': 'A fachada está apagada, o salão não comporta o movimento ou o escritório não ajuda a equipe.'},
    {'t': 'Precisa de projeto para aprovar', 'd': 'Ampliações e mudanças na fachada ou na estrutura podem exigir projeto aprovado e responsável técnico.'}],
  'incluso': ['Briefing focado no seu negócio e no seu cliente', 'Levantamento do espaço', 'Layout e fluxo: atendimento, estoque, produção e equipe',
              'Projeto de fachada', 'Imagens 3D', 'Detalhamento de interiores: marcenaria, iluminação e revestimentos',
              'Lista de materiais', 'Responsabilidade técnica (RRT/ART)'],
  'incluso_validar': 'Confirmar escopo padrão do projeto comercial.',
  'etapas': [{'t': 'Conversa e proposta', 'd': 'Entendemos o negócio, o público e o orçamento.'},
             {'t': 'Conceito e 3D', 'd': 'Layout, fachada e imagens 3D para você aprovar.'},
             {'t': 'Detalhamento', 'd': 'Projeto pronto para orçar e executar por etapas, se preferir.'},
             {'t': 'Entrega', 'd': 'Arquivos finais com responsabilidade técnica e suporte para tirar dúvidas.'}],
  'projetos': ['sibrama', 'serve-bem', 'queijo-e-carne'], 'depoimento': 'eloes',
  'faq': [
    {'p': 'Vocês fazem projeto para sala comercial pequena?', 'r': '<p>Sim. Projetos pequenos são os que mais ganham com planejamento: cada metro precisa trabalhar a favor do negócio.</p>'},
    {'p': 'O projeto inclui a criação da logomarca?', 'r': '<p>Não criamos logotipos, mas aplicamos a sua identidade visual na fachada e nos ambientes, como fizemos na Lancheria Serve Bem.</p>'},
    {'p': 'Dá para fazer a obra por etapas?', 'r': '<p>Sim. O projeto detalhado permite priorizar o que traz mais retorno primeiro — fachada, salão ou área de produção — e seguir conforme o caixa.</p>'},
    {'p': 'Preciso de aprovação na Prefeitura para reformar minha loja?', 'r': '<p>Depende do que muda. Alterações de área, de estrutura ou de fachada podem exigir projeto aprovado. Avaliamos o seu caso na conversa inicial e, se for preciso, cuidamos do projeto para aprovação.</p>'},
    {'p': 'Quanto custa?', 'r': '<p>Depende da área e do escopo. Projetos a partir de <span class="ph">[PLACEHOLDER: valor de referência]</span>. O orçamento é gratuito.</p>'},
    MISSAO_FAQ],
  'wa': 'Olá! Vim pela página de Projeto comercial no site da Base Jr e quero um orçamento para o meu negócio.',
  'og': 'projeto-comercial',
 },
 {
  'slug': 'regularizacao-de-imovel', 'valor': 'regularizacao', 'icone': 'doc',
  'menu': 'Regularização de imóvel', 'menu_desc': 'Aprovação de projeto na Prefeitura',
  'card': 'Levantamento, projeto e responsável técnico para regularizar e aprovar seu imóvel na Prefeitura.',
  'title': 'Regularização de Imóvel em Santa Maria | Base Jr (UFSM)',
  'description': 'Regularize casa ou ampliação em Santa Maria: levantamento, projeto e aprovação na Prefeitura com responsável técnico (ART/RRT). Orçamento grátis em 24h.',
  'eyebrow': 'Aprovação e regularização',
  'h1': 'Regularização de imóvel em Santa Maria',
  'variantes': {'aprovacao': 'Aprovação de projeto na Prefeitura de Santa Maria', 'ampliacao': 'Regularização de ampliação em Santa Maria',
                'casa': 'Regularização de casa em Santa Maria'},
  'sub': 'Construiu ou ampliou sem projeto aprovado? Vai vender, financiar ou fazer inventário? Fazemos o levantamento do imóvel e o projeto para a Prefeitura de Santa Maria, com responsável técnico, para você deixar tudo em dia.',
  'bullets': ['Levantamento no local e projeto conforme as regras do município', 'Responsabilidade técnica (ART/RRT) de profissional habilitado', 'Acompanhamento das exigências da Prefeitura até a aprovação'],
  'hero_img': None, 'blueprint': 'regularizacao',
  'prazo': 'prazo médio da nossa etapa', 'investimento': 'valor “a partir de”, se aprovado',
  'para_quem': [
    {'t': 'Vai vender ou financiar', 'd': 'Compradores e bancos costumam exigir a construção regularizada e averbada na matrícula.'},
    {'t': 'Construiu ou ampliou sem aprovação', 'd': 'Garagem, ampliação, segundo pavimento: regularizar evita problemas na hora de vender ou financiar.'},
    {'t': 'Inventário ou partilha', 'd': 'Com a construção regularizada, a divisão do imóvel entre herdeiros fica mais simples.'}],
  'incluso': ['Análise da documentação do imóvel (matrícula, IPTU, projetos antigos)', 'Levantamento métrico no local',
              'Verificação das regras municipais (Plano Diretor e Código de Obras)', 'Projeto arquitetônico de regularização',
              'ART/RRT de profissional habilitado', 'Protocolo e acompanhamento das exigências na Prefeitura',
              'Orientação sobre os próximos passos (habite-se e averbação no Registro de Imóveis)'],
  'incluso_validar': 'Confirmar se a Base faz o protocolo/acompanhamento na Prefeitura e o que fica com o cliente (taxas, cartório).',
  'etapas': [{'t': 'Análise gratuita', 'd': 'Você envia os documentos e a gente explica o caminho.'},
             {'t': 'Levantamento', 'd': 'Medimos o imóvel no local e conferimos as regras.'},
             {'t': 'Projeto e ART/RRT', 'd': 'Projeto de regularização com responsável técnico.'},
             {'t': 'Aprovação', 'd': 'Protocolo e respostas às exigências até a aprovação.'}],
  'projetos': [], 'depoimento': 'gabriel',
  'docs': ['Matrícula atualizada do imóvel (Registro de Imóveis)', 'Carnê ou certidão do IPTU', 'Documento de identidade e CPF do proprietário', 'Projetos ou plantas antigas, se existirem', 'Fotos atuais do imóvel (ajudam na análise inicial)'],
  'faq': [
    {'p': 'Quanto custa regularizar um imóvel em Santa Maria?', 'r': '<p>O valor depende da área, da situação do imóvel e do que precisa ser apresentado. Além do projeto, há taxas municipais e, depois, custos de cartório, pagos diretamente aos órgãos. Na proposta, deixamos claro o que está incluso. Projetos a partir de <span class="ph">[PLACEHOLDER: valor de referência]</span>.</p>'},
    {'p': 'Quanto tempo demora?', 'r': '<p>A nossa parte — levantamento e projeto — leva em média <span class="ph">[PLACEHOLDER: prazo médio]</span>. O tempo de análise da Prefeitura varia e não depende da Base Jr; acompanhamos as exigências até a aprovação.</p>'},
    {'p': 'Meu imóvel não segue todas as regras. Dá para regularizar?', 'r': '<p>Depende do caso. Na análise inicial verificamos se é possível regularizar como está ou se serão necessárias adequações, e explicamos as alternativas antes de qualquer contratação.</p>'},
    {'p': 'Quais documentos eu preciso?', 'r': '<p>Em geral: matrícula atualizada, IPTU, documento do proprietário e, se houver, projetos antigos. Confirmamos a lista exata para o seu caso.</p>'},
    {'p': 'O que é ART e RRT?', 'r': '<p>São os registros de responsabilidade técnica: a ART é do engenheiro (CREA) e o RRT é do arquiteto (CAU). Eles identificam o profissional que responde tecnicamente pelo serviço.</p>'},
    MISSAO_FAQ],
  'wa': 'Olá! Vim pela página de Regularização de imóvel no site da Base Jr e quero saber como regularizar meu imóvel.',
  'og': 'regularizacao-de-imovel',
 },
 {
  'slug': 'projeto-eletrico-e-hidrossanitario', 'valor': 'complementares', 'icone': 'bolt',
  'menu': 'Elétrico e hidrossanitário', 'menu_desc': 'Projetos complementares com ART',
  'card': 'Projetos elétrico e hidrossanitário para casa e pequeno comércio, com ART de engenheiro.',
  'title': 'Projeto Elétrico e Hidrossanitário em Santa Maria | Base Jr',
  'description': 'Projeto elétrico e hidrossanitário para casa e pequeno comércio em Santa Maria, com ART de engenheiro habilitado. Mais segurança na obra. Orçamento grátis.',
  'eyebrow': 'Projetos complementares',
  'h1': 'Projeto elétrico e hidrossanitário em Santa Maria',
  'variantes': {'eletrico': 'Projeto elétrico residencial em Santa Maria', 'hidrossanitario': 'Projeto hidrossanitário em Santa Maria',
                'hidraulico': 'Projeto hidráulico residencial em Santa Maria'},
  'sub': 'Instalação bem projetada evita choque, curto, vazamento e conta alta. Desenvolvemos os projetos elétrico e hidrossanitário da sua casa ou pequeno comércio seguindo as normas técnicas, com ART de engenheiro habilitado.',
  'bullets': ['Dimensionamento conforme as normas da ABNT (NBR 5410, NBR 5626 e NBR 8160)', 'Compatível com o projeto arquitetônico: menos quebra-quebra na obra', 'ART de engenheiro habilitado'],
  'hero_img': None, 'blueprint': 'complementares',
  'prazo': 'prazo médio', 'investimento': 'valor “a partir de”, se aprovado',
  'para_quem': [
    {'t': 'Vai construir', 'd': 'Os complementares definem por onde passam fios e canos — e evitam quebrar parede depois.'},
    {'t': 'Vai reformar ou ampliar', 'd': 'Mais tomadas, ar-condicionado, chuveiro mais potente: a instalação antiga pode não aguentar.'},
    {'t': 'Precisa para aprovação ou financiamento', 'd': 'Alguns processos exigem os projetos complementares com responsável técnico.'}],
  'incluso': ['Projeto elétrico: quadro de cargas, circuitos, pontos de tomada e iluminação, diagrama unifilar, condutores e proteções',
              'Projeto hidrossanitário: água fria (e quente, se houver), esgoto e reservatório',
              'Compatibilização com o projeto arquitetônico', 'Memorial descritivo e lista de materiais', 'ART do engenheiro responsável'],
  'incluso_validar': 'Confirmar se águas pluviais e água quente entram no escopo padrão.',
  'etapas': [{'t': 'Envio da planta', 'd': 'Você manda a planta (PDF ou DWG) e conta como vai usar o imóvel.'},
             {'t': 'Levantamento de cargas', 'd': 'Listamos equipamentos, pontos e consumo previstos.'},
             {'t': 'Projeto e memorial', 'd': 'Dimensionamento conforme as normas e compatibilização.'},
             {'t': 'Entrega com ART', 'd': 'Pranchas, memorial e lista de materiais para orçar.'}],
  'projetos': [], 'depoimento': 'gabriel',
  'faq': [
    {'p': 'Preciso de projeto elétrico para minha casa?', 'r': '<p>Para construção nova e para reformas que mudam a instalação, é o recomendado — e muitas vezes exigido em aprovações e financiamentos. A NBR 5410 estabelece os requisitos de segurança das instalações elétricas de baixa tensão.</p>'},
    {'p': 'Posso contratar só o elétrico ou só o hidrossanitário?', 'r': '<p>Pode. Fazer os dois juntos facilita a compatibilização, mas cada um pode ser contratado separadamente.</p>'},
    {'p': 'Já tenho o projeto arquitetônico de outro escritório. Vocês fazem só os complementares?', 'r': '<p>Sim. Basta enviar a planta em PDF ou DWG.</p>'},
    {'p': 'Quem assina o projeto?', 'r': '<p>Um engenheiro habilitado parceiro da Base Jr, com ART registrada no CREA-RS.</p>'},
    {'p': 'Quanto custa?', 'r': '<p>Depende da área e do número de pontos. Projetos a partir de <span class="ph">[PLACEHOLDER: valor de referência]</span>. O orçamento é gratuito.</p>'},
    MISSAO_FAQ],
  'wa': 'Olá! Vim pela página de Projeto elétrico e hidrossanitário no site da Base Jr e quero um orçamento.',
  'og': 'projeto-eletrico-e-hidrossanitario',
 },
]
SV = {s['slug']: s for s in SERVICOS}

FAQ_HOME = [
    {'p': 'O orçamento é gratuito mesmo?', 'r': '<p>Sim. Você conta o que precisa, a gente conversa e envia uma proposta com escopo, prazo e valor por escrito. Não há cobrança nem compromisso para pedir.</p>'},
    {'p': 'Quem assina os projetos?', 'r': '<p>Os projetos são desenvolvidos por estudantes de Arquitetura e Engenharia Civil da UFSM e revisados por profissionais habilitados parceiros, que assinam a responsabilidade técnica (RRT ou ART).</p>'},
    {'p': 'Por que o preço é mais acessível?', 'r': MISSAO_FAQ['r']},
    {'p': 'Em quanto tempo vocês respondem?', 'r': '<p>Em até 24 horas úteis, pelo WhatsApp ou pelo canal que você preferir.</p>'},
    {'p': 'Vocês atendem fora de Santa Maria?', 'r': '<p>Sim, atendemos Santa Maria e cidades da região central do RS. Reuniões podem ser online.</p>'},
    {'p': 'Vocês executam obras?', 'r': '<p>Não. Somos especialistas em projeto: arquitetura, interiores, regularização e complementares. Com o projeto em mãos, você contrata a obra com muito mais segurança.</p>'},
]

POSTS = [
    {'slug': 'quanto-custa-construir-casa-santa-maria', 'titulo': 'Quanto custa construir uma casa em Santa Maria? O CUB-RS explicado', 'seo_title': 'Quanto Custa Construir Casa em Santa Maria (CUB-RS 2026)',
     'resumo': 'Valores oficiais do CUB-RS por padrão de acabamento, exemplos de 70 a 150 m² e o que fica de fora da conta.',
     'data': '2026-12-11', 'data_fmt': '11 de dezembro de 2026', 'leitura': '6 min', 'img': 'amabile-area-gourmet', 'cat': 'Custos de obra'},
    {'slug': 'precisa-de-projeto-para-reformar', 'titulo': 'Preciso de projeto para reformar? Quando a reforma exige ART/RRT e aprovação', 'seo_title': 'Precisa de Projeto para Reformar? NBR 16280 e ART/RRT',
     'resumo': 'O que diz a NBR 16280 para apartamentos, quando a Prefeitura entra na história e como evitar dor de cabeça.',
     'data': '2026-12-11', 'data_fmt': '11 de dezembro de 2026', 'leitura': '5 min', 'img': 'cozinha-reforma-depois-2', 'cat': 'Reforma'},
]

# Responsáveis técnicos parceiros (portfólio 2026)
RESPONSAVEIS = {
    'gabriel': {'nome': 'Arq. Gabriel Munhoz', 'papel': 'Arquiteto parceiro', 'iniciais': 'GM', 'registro': 'assina o RRT (CAU)',
                'texto': 'Assessora todos os projetos de arquitetura da Base Jr: revisa as decisões de projeto e assina a responsabilidade técnica.'},
    'resoluto': {'nome': 'Resoluto Engenharia', 'papel': 'Eng. Guilherme Lotito', 'iniciais': 'RE', 'registro': 'assina a ART (CREA)',
                 'texto': 'Assessora os projetos de engenharia: aprovação e regularização, hidrossanitário e elétrico.'},
    'ufsm': {'nome': 'UFSM', 'papel': 'Universidade Federal de Santa Maria', 'iniciais': 'UF', 'registro': 'Empresa júnior vinculada',
             'texto': 'Cede o espaço no Centro de Tecnologia e oferece o suporte de professores, engenheiros e arquitetos.'},
}
EXTRA = {
    'projeto-de-casa': {'resp': ['gabriel', 'resoluto'], 'rel': ['projeto-eletrico-e-hidrossanitario', 'regularizacao-de-imovel', 'reforma-e-interiores'], 'leia': 'quanto-custa-construir-casa-santa-maria', 'ancora': True},
    'reforma-e-interiores': {'resp': ['gabriel', 'resoluto'], 'rel': ['projeto-de-casa', 'projeto-eletrico-e-hidrossanitario', 'projeto-comercial'], 'leia': 'precisa-de-projeto-para-reformar'},
    'projeto-comercial': {'resp': ['gabriel', 'resoluto'], 'rel': ['projeto-eletrico-e-hidrossanitario', 'regularizacao-de-imovel', 'reforma-e-interiores'], 'leia': 'precisa-de-projeto-para-reformar'},
    'regularizacao-de-imovel': {'resp': ['resoluto', 'gabriel'], 'rel': ['projeto-de-casa', 'projeto-eletrico-e-hidrossanitario', 'reforma-e-interiores'], 'leia': 'precisa-de-projeto-para-reformar'},
    'projeto-eletrico-e-hidrossanitario': {'resp': ['resoluto'], 'rel': ['projeto-de-casa', 'regularizacao-de-imovel', 'reforma-e-interiores'], 'leia': 'quanto-custa-construir-casa-santa-maria'},
}
for _s in SERVICOS: _s.update(EXTRA[_s['slug']])
PO = {p['slug']: p for p in POSTS}

# "Quem confia" — clientes do diagnóstico Baratotal (confirmar autorização de uso dos logos)
CLIENTES = [('Cruz Vermelha Farmácia de Manipulação','cruz-vermelha'),('Analu Pães de Queijo','analu'),('Sibrama','sibrama'),('Queijo e Carne','queijo-e-carne'),
            ('Armazém Binato','armazem-binato'),('Quitanda com Mais','quitanda-com-mais'),('Ceolin Odontologia','ceolin-odontologia'),('Pulsar Incubadora UFSM','pulsar-incubadora-ufsm'),
            ('GEPOC','gepoc'),('Stars ACLRD','stars-aclrd'),('Art Couro','art-couro'),('Bella Motoshop','bella-motoshop'),('Órion Mundo Místico','orion'),
            ('Musiartes','musiartes'),('Los Pofi Culinária Veg','los-pofi')]
PARCEIROS = [('UFSM','ufsm'),('InovaTec UFSM — Parque Tecnológico','inovatec-ufsm'),('Gabriel Munhoz — Arquitetura','gabriel-munhoz'),
             ('Resoluto Engenharia','resoluto'),('Prasino Arquitetura e Engenharia','prasino'),('Falk Tintas','falk-tintas')]

# =====================================================================
# V4 — estrutura enxuta: textos curtos, imagens curadas, menos repetição
# =====================================================================

# Depoimento curto publicado no Instagram da Base Jr (@oficialbasejr, "Feedback - Lídia")
DEPOIMENTOS['lidia'] = {'nome': 'Lídia Einsfeld', 'iniciais': 'LE', 'servico': 'Projeto de interiores residencial',
                        'texto': 'A primeira vez que eu percebi que eu tinha comprado uma casa, a minha casa, foi quando eu abri o projeto da Base Jr.'}
# Trechos fiéis dos depoimentos longos (para blocos de citação)
DEPOIMENTOS['pedro']['curto'] = 'Desde o primeiro contato, senti que o meu sonho estava se transformando em realidade.'
DEPOIMENTOS['eloes']['curto'] = 'Cada palavra, cada desejo foram se transformando e, aos poucos, o projeto tomando forma além do esperado.'
DEPOIMENTOS['gabriel']['curto'] = 'Fui muito bem atendido pelo pessoal, que trabalhou com muita dedicação, competência e qualidade.'
DEPOIMENTOS['lidia']['curto'] = DEPOIMENTOS['lidia']['texto']

# Home: os 3 serviços principais, cada um com a sua melhor imagem
HOME_SERV = [
    {'slug': 'projeto-de-casa', 'titulo': 'Projeto de casa', 'texto': 'Da planta à aprovação na Prefeitura, com imagens 3D.',
     'img': 'amabile-area-gourmet', 'alt': 'Área gourmet com ilha em madeira e banquetas, Projeto Amabile da Base Jr'},
    {'slug': 'reforma-e-interiores', 'titulo': 'Reforma e interiores', 'texto': 'Cozinha, banheiro, sala ou o apartamento inteiro.',
     'img': 'cozinha-reforma-depois-1', 'alt': 'Cozinha reformada com ilha e banquetas brancas, projeto da Base Jr'},
    {'slug': 'projeto-comercial', 'titulo': 'Projeto comercial', 'texto': 'Fachadas e interiores de lojas, restaurantes e escritórios.',
     'img': 'serve-bem-salao', 'alt': 'Salão da Lancheria Serve Bem com cadeiras amarelas e letreiro em neon, projeto da Base Jr'},
]
HOME_MAIS = ['regularizacao-de-imovel', 'projeto-eletrico-e-hidrossanitario']

# Home: projetos em destaque (curadoria das melhores imagens do portfólio 2026)
DESTAQUES = [
    {'img': 'escritorio-depois-1', 'titulo': 'Escritório corporativo', 'cat': 'Comercial', 'href': 'portfolio.html#caso-escritorio',
     'alt': 'Escritório com estações de trabalho, cadeiras laranja e armários sob medida, projeto da Base Jr'},
    {'img': 'amabile-cozinha-churrasqueira', 'titulo': 'Área gourmet Amabile', 'cat': 'Residencial', 'href': 'portfolio.html',
     'alt': 'Churrasqueira revestida em pedra, bancada e banquetas na área gourmet do Projeto Amabile'},
    {'img': 'sibrama-depois', 'titulo': 'Fachada da loja Sibrama', 'cat': 'Comercial', 'href': 'portfolio.html#caso-sibrama',
     'alt': 'Fachada noturna da loja Sibrama com vitrines iluminadas e a cor roxa da marca'},
    {'img': 'quarto-infantil-depois', 'titulo': 'Quarto infantil', 'cat': 'Interiores', 'href': 'portfolio.html',
     'alt': 'Quarto infantil com cama com nichos, prateleiras e luminárias de nuvem'},
    {'img': 'interiores-cozinha', 'titulo': 'Cozinha planejada', 'cat': 'Interiores', 'href': 'portfolio.html',
     'alt': 'Cozinha em L com armários em madeira e branco e trilho de iluminação'},
]

# Home: os 3 motivos para confiar (substituem selos, cartões e blocos repetidos)
PILARES = [
    {'t': 'Formação UFSM', 'd': 'Estudantes de Arquitetura e Urbanismo e de Engenharia Civil desenvolvem cada projeto, com apoio de professores da universidade.'},
    {'t': 'Responsabilidade técnica', 'd': 'O arquiteto Gabriel Munhoz (CAU) e o engenheiro Guilherme Lotito, da Resoluto Engenharia (CREA), revisam e assinam o RRT ou a ART.'},
    {'t': 'Sem fins lucrativos', 'd': 'A receita volta para a formação dos alunos (Lei 13.267/2016). Por isso o preço é mais acessível.'},
]

# Home: 4 perguntas (as objeções que mais travam o pedido). O schema FAQPage usa as mesmas.
FAQ_HOME_V4 = [FAQ_HOME[0], FAQ_HOME[3], FAQ_HOME[5], FAQ_HOME[4]]

ETAPAS_CURTAS = ['Conversa e proposta por escrito', 'Estudo e imagens 3D', 'Projeto final revisado', 'Aprovação e entrega com RRT/ART']

# Logos na faixa "Quem já confiou" (versão curta: 10)
CLIENTES_TOP = [c for c in CLIENTES if c[1] in ('sibrama', 'queijo-e-carne', 'ceolin-odontologia', 'armazem-binato', 'cruz-vermelha',
                                               'quitanda-com-mais', 'pulsar-incubadora-ufsm', 'bella-motoshop', 'analu', 'musiartes')]

# Landing pages: versões curtas (máx. ~25 palavras no subtítulo, 3 bullets curtos, 6 itens no escopo)
V4_LP = {
 'projeto-de-casa': {
   'gal_titulo': 'Casas projetadas pela Base Jr',
   'sub': 'Planta, imagens 3D e projeto para aprovação na Prefeitura, desenvolvidos por estudantes da UFSM e assinados por profissionais habilitados.',
   'bullets': ['Imagens 3D para ver a casa antes da obra', 'Projeto pronto para aprovar na Prefeitura', 'RRT/ART de profissional habilitado'],
   'galeria': [('casa-sandra-carlos-fachada', 'Residência Sandra e Carlos'), ('amabile-area-gourmet', 'Área gourmet Amabile'), ('amabile-cozinha-churrasqueira', 'Churrasqueira Amabile'), ('residencial-cozinha-jantar', 'Cozinha integrada')],
   'incluso': ['Briefing com a família, no CT/UFSM ou online', 'Análise do terreno e das regras da Prefeitura', 'Estudo preliminar: planta, setorização e volumetria',
               'Imagens 3D da fachada e dos ambientes principais', 'Projeto legal para aprovação, com RRT/ART', 'Orientação sobre os projetos complementares'],
   'dep': 'pedro'},
 'reforma-e-interiores': {
   'gal_titulo': 'Reformas e interiores da Base Jr',
   'sub': 'Layout, marcenaria, iluminação e materiais definidos antes da obra, para investir no que importa e evitar retrabalho.',
   'bullets': ['Imagens 3D e lista de materiais para orçar', 'Marcenaria e iluminação sob medida', 'Plano de reforma com ART/RRT para o condomínio'],
   'galeria': [('cozinha-reforma-depois-1', 'Reforma de cozinha'), ('interiores-sala-jantar', 'Sala de estar e jantar'), ('quarto-infantil-depois', 'Quarto infantil'), ('interiores-cozinha', 'Cozinha planejada')],
   'incluso': ['Medição e levantamento do que existe hoje', 'Estudo de layout com opções de distribuição', 'Imagens 3D dos ambientes',
               'Detalhamento de marcenaria e iluminação', 'Paginação de pisos e lista de materiais', 'Plano de reforma com ART/RRT, quando o condomínio exige'],
   'dep': 'lidia'},
 'projeto-comercial': {
   'gal_titulo': 'Espaços comerciais da Base Jr',
   'sub': 'Fachada e interiores que atraem clientes e organizam a operação, no orçamento de quem está crescendo.',
   'bullets': ['Fachada e ambientes com a identidade da marca', 'Layout pensado para o cliente e para a equipe', 'Imagens 3D para decidir antes da obra'],
   'galeria': [('serve-bem-salao', 'Lancheria Serve Bem'), ('escritorio-depois-1', 'Escritório corporativo'), ('sibrama-depois', 'Fachada da loja Sibrama'), ('queijo-e-carne-fachada', 'Hamburgueria Queijo e Carne')],
   'incluso': ['Briefing sobre o seu negócio e o seu cliente', 'Layout e fluxo: atendimento, estoque e equipe', 'Projeto de fachada e comunicação visual',
               'Imagens 3D', 'Detalhamento de marcenaria, iluminação e revestimentos', 'Responsabilidade técnica (RRT/ART)'],
   'dep': 'eloes'},
 'regularizacao-de-imovel': {
   'gal_titulo': '',
   'sub': 'Levantamento do imóvel e projeto para a Prefeitura de Santa Maria, com responsável técnico, para vender, financiar ou fazer inventário.',
   'bullets': ['Levantamento no local e projeto conforme o município', 'ART/RRT de profissional habilitado', 'Acompanhamento das exigências até a aprovação'],
   'galeria': [],
   'incluso': ['Análise da documentação (matrícula, IPTU, projetos antigos)', 'Levantamento métrico no local', 'Verificação do Plano Diretor e do Código de Obras',
               'Projeto arquitetônico de regularização', 'ART/RRT de profissional habilitado', 'Protocolo e acompanhamento na Prefeitura'],
   'dep': 'gabriel'},
 'projeto-eletrico-e-hidrossanitario': {
   'gal_titulo': '',
   'sub': 'Projetos elétrico e hidrossanitário da sua casa ou pequeno comércio, conforme as normas da ABNT e com ART de engenheiro.',
   'bullets': ['Conforme NBR 5410, NBR 5626 e NBR 8160', 'Compatível com o projeto arquitetônico', 'ART de engenheiro habilitado'],
   'galeria': [],
   'incluso': ['Quadro de cargas, circuitos e diagrama unifilar', 'Pontos de tomada e iluminação', 'Água fria, água quente (se houver) e esgoto',
               'Compatibilização com o arquitetônico', 'Memorial descritivo e lista de materiais', 'ART do engenheiro responsável'],
   'dep': 'gabriel'},
}
for _s in SERVICOS: _s['v4'] = V4_LP[_s['slug']]

# =====================================================================
# V5 — aplicação do benchmark (celular primeiro, páginas de projeto,
#      blocos que só aparecem quando a Base preencher os dados reais)
# =====================================================================

# Microsoft Clarity (mapas de calor e gravações). Vazio = desligado.
# Só carrega depois que o visitante aceita os cookies de medição.
SITE['clarity'] = ''

# Perfil no Google (Perfil da Empresa). A nota só aparece no site com 5+ avaliações.
SITE['google'] = {'url': None, 'nota': None, 'avaliacoes': None}

# Faixa institucional no rodapé (como no site da Poli Júnior): nossa logo + cursos + UFSM.
# Para os cursos, coloque o arquivo oficial (SVG ou PNG com fundo transparente) em
# site/assets/img/institucional/ e preencha 'arquivo'. Enquanto for None, aparece o nome do curso.
INSTITUCIONAIS = [
    {'nome': 'Curso de Engenharia Civil, Centro de Tecnologia da UFSM', 'sub': 'UFSM', 'arquivo': 'engenharia-civil-ct-ufsm.webp', 'w': 53, 'url': None, 'cls': 'inst5__alto'},
    {'nome': 'Curso de Arquitetura e Urbanismo da UFSM (CAU UFSM)', 'sub': 'UFSM', 'arquivo': 'cau-ufsm-claro.webp', 'w': 101, 'url': None},
    {'nome': 'Universidade Federal de Santa Maria', 'sub': '', 'arquivo': 'ufsm-claro.webp', 'w': 57, 'url': 'https://www.ufsm.br'},
]

# Equipe (página Sobre; na Home só aparece quando houver foto)
# EQUIPE_FOTO: nome do arquivo em site/assets/img/ (ex.: 'equipe-2026.webp')
# EQUIPE: [{'nome': 'Nome Sobrenome', 'curso': 'Arquitetura e Urbanismo', 'cargo': 'Diretora de Projetos'}]
EQUIPE_FOTO = None
EQUIPE = []

# Na mídia: a seção só aparece com 2+ itens. Ex.: {'veiculo': 'Diário de Santa Maria', 'titulo': '…', 'url': '…', 'data': '2027-03-10'}
MIDIA = []

# Projeto Lídia (publicado no Instagram da Base: interiores residencial, NPS 100, CSAT 100)
PROJETOS.append({'id': 'lidia', 'titulo': 'Projeto Lídia — sala de estar', 'cat': 'reforma', 'label': 'Interiores', 'vclass': '',
                 'imgs': ['lidia-sala'],
                 'alts': ['Sala de estar com parede azul-petróleo, sofá claro, estante baixa com livros e tapete geométrico'],
                 'resumo': 'Sala de estar em azul-petróleo, com estante baixa para os livros, iluminação de destaque na parede e tapete geométrico.',
                 'tags': ['Interiores', 'Residencial'], 'avaliacao': 'NPS 100 e CSAT 100 na pesquisa desta entrega', 'depoimento': 'lidia'})
P['lidia'] = PROJETOS[-1]
DEPOIMENTOS['lidia'].update({'img': 'lidia-sala', 'projeto': 'lidia',
                             'alt': 'Sala de estar do Projeto Lídia, com parede azul-petróleo e sofá claro'})

# Serviço de cada projeto (liga a página do projeto à landing page certa)
for _p in PROJETOS:
    _p.setdefault('servico', {'residencial': 'projeto-de-casa', 'comercial': 'projeto-comercial'}.get(_p['cat'], 'reforma-e-interiores'))
    # Ficha técnica: preencha quando tiver o dado (None = não aparece)
    for _k in ('bairro', 'area_m2', 'ano'):
        _p.setdefault(_k, None)

# Formulário: tipo de imóvel deduzido do serviço (a pergunta é pulada)
for _s in SERVICOS_FORM:
    _s['imovel'] = {'projeto-de-casa': 'Casa', 'projeto-comercial': 'Comercial'}.get(_s['valor'], '')

# Landing pages: o que ter em mãos na primeira conversa + valor e prazo reais (None = placeholder)
_TRAZER = {
    'projeto-de-casa': ['Matrícula ou escritura do terreno', 'Medidas do terreno (ou levantamento topográfico, se tiver)', 'Fotos do terreno e da rua', 'Referências de casas que você gosta'],
    'reforma-e-interiores': ['Planta do imóvel (da construtora ou do condomínio) ou as medidas', 'Fotos dos ambientes como estão hoje', 'Regras do condomínio para reformas, se for apartamento', 'Referências do que você gosta'],
    'projeto-comercial': ['Planta ou medidas do ponto', 'Fotos da fachada e do interior', 'Logo e cores da marca', 'Regras do shopping ou do condomínio, se houver'],
    'regularizacao-de-imovel': ['Matrícula do imóvel', 'Carnê do IPTU', 'Projetos antigos aprovados, se houver', 'Fotos do imóvel por dentro e por fora'],
    'projeto-eletrico-e-hidrossanitario': ['Projeto arquitetônico (PDF ou DWG)', 'Lista de equipamentos (chuveiros, ar-condicionado, forno)', 'Tipo de ligação de energia, se já souber', 'Fotos do local, se for reforma'],
}
for _s in SERVICOS:
    _s['v4']['trazer'] = _TRAZER[_s['slug']]
    _s['v4'].setdefault('valor_real', None)   # ex.: 'R$ 3.500'
    _s['v4'].setdefault('prazo_real', None)   # ex.: '45 a 60 dias'
# Referência de mercado (aparece só ao lado de um valor real)
MERCADO = {'faixa': 'R$ 2.296 a R$ 6.900', 'fonte': 'Cronoshare', 'url': 'https://www.cronoshare.com.br/quanto-custa/projeto-arquitetura'}

# Imagem → página do projeto (usada pelas galerias e pela grade da Home)
IMG_PROJ = {img: _p['id'] for _p in PROJETOS for img in _p['imgs']}
for _d in DESTAQUES:
    if _d['img'] in IMG_PROJ:
        _d['href'] = 'projetos/' + IMG_PROJ[_d['img']] + '.html'


# ---------------------------------------------------------------- V7
# Dados que ainda faltam: o site omite a linha enquanto o valor for None (nada de [PLACEHOLDER] para o visitante).
SITE['atendimento'] = None   # ex.: 'segunda a sexta, das 8h às 18h'
SITE['cnpj'] = None          # ex.: '00.000.000/0001-00'
HOME_SERV[1]['titulo'] = 'Projeto de reforma e interiores'   # taste-skill copy-headings: o título nomeia o serviço
# v7: "Em quanto tempo vocês respondem?" sai da home: o prazo de 24h úteis já aparece no herói e no formulário (taste-skill: um fato, uma vez)
FAQ_HOME_V4[:] = [q for q in FAQ_HOME_V4 if not q['p'].startswith('Em quanto tempo')]

# v27: retrato de um integrante na faixa final da home (recortado, fundo transparente).
# Ex.: {'arquivo': 'projetos/integrante-base.webp', 'alt': 'Integrante da Base Jr ...', 'w': 300, 'h': 520}
RETRATO = {'arquivo': 'projetos/integrante-base.webp', 'alt': 'Integrante da Base Jr sorrindo, de braços cruzados, com a camiseta da empresa', 'w': 560, 'h': 1029}

# v27h: perguntas frequentes curtas (home e Sobre). Só fatos já confirmados no site.
FAQ_HOME_V27 = [
    {'p': 'Quanto custa um projeto?', 'r': '<p>Depende do tipo de projeto, da área e do que ele precisa incluir. Você conta o que precisa e recebe uma proposta com escopo, prazo e valor por escrito, em até 24h úteis.</p>'},
    {'p': 'Quem assina os projetos?', 'r': '<p>Os projetos são feitos por estudantes de Arquitetura e Engenharia Civil da UFSM e revisados por profissionais habilitados parceiros, que assinam a responsabilidade técnica (RRT ou ART) quando o projeto exige.</p>'},
    {'p': 'Por que o preço é mais acessível?', 'r': MISSAO_FAQ['r']},
    {'p': 'O projeto já sai pronto para aprovar na Prefeitura?', 'r': '<p>Sim. Entregamos o projeto no formato exigido pela Prefeitura de Santa Maria e orientamos o protocolo. As taxas municipais e o tempo de análise da Prefeitura não dependem da Base Jr.</p>'},
    {'p': 'Vocês executam obras?', 'r': '<p>Não. Somos especialistas em projeto: arquitetura, interiores e regularização. Com o projeto em mãos, você contrata a obra com muito mais segurança.</p>'},
    {'p': 'Vocês atendem fora de Santa Maria?', 'r': '<p>Sim, atendemos Santa Maria e cidades da região central do RS. As reuniões também podem ser online.</p>'},
]
FAQ_SOBRE_V27 = [
    {'p': 'O que é uma empresa júnior?', 'r': '<p>É uma associação sem fins lucrativos formada por estudantes de graduação, que aprendem fazendo projetos reais para clientes, como prevê a Lei 13.267/2016.</p>'},
    {'p': 'Se o projeto é feito por estudantes, quem é o responsável técnico?', 'r': '<p>Profissionais habilitados parceiros, arquiteto e engenheiro, revisam os projetos e assinam a responsabilidade técnica (RRT ou ART) quando o projeto exige.</p>'},
    {'p': 'Para onde vai o dinheiro dos projetos?', 'r': '<p>A Base Jr não distribui lucro: a receita é reinvestida na formação dos estudantes, como determina a Lei 13.267/2016.</p>'},
    {'p': 'A Base Jr tem vínculo com a UFSM?', 'r': '<p>Sim. Ela é ligada aos cursos de Engenharia Civil e de Arquitetura e Urbanismo da UFSM, que aprovou o plano acadêmico da empresa (Resolução nº 130/2023).</p>'},
    {'p': 'Como faço para entrar na Base Jr?', 'r': '<p>Se você estuda Engenharia Civil ou Arquitetura e Urbanismo na UFSM, acompanhe o processo seletivo no <a href="https://www.instagram.com/oficialbasejr/" target="_blank" rel="noopener">Instagram da Base Jr</a>.</p>'},
]

# v27i: fotos das gestões no Sobre ("Uma equipe que muda todo ano"). Passam sozinhas para o lado.
# Para incluir uma gestão antiga: gere a imagem (480–1600 px) em assets/img/projetos/ e adicione um item.
# 'legenda' é opcional (ex.: 'Gestão 2023'); deixe vazio se não tiver certeza do ano.
GESTOES = [
    {'img': 'equipe-campus', 'alt': 'Equipe da Base Jr reunida entre os pinheiros do campus da UFSM, com a bandeira da empresa', 'legenda': ''},
    {'img': 'equipe-evento', 'alt': 'Membros da Base Jr em um palco, com a bandeira da empresa e um troféu', 'legenda': ''},
    {'img': 'equipe-escadaria', 'alt': 'Equipe da Base Jr de braços cruzados em uma escadaria do campus da UFSM, com a bandeira da empresa', 'legenda': ''},
]

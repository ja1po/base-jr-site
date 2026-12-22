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
    # Endereço que recebe os pedidos do formulário. Vazio = a pessoa envia pelo WhatsApp ou e-mail.
    # Passo a passo: docs/registro-de-pedidos.md
    'form_endpoint': '',
    # Por quanto tempo a Base Jr. guarda os pedidos (ex.: '12 meses'). Decisão da diretoria; vai para a Política de Privacidade.
    'form_retencao': '',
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
    {'id': 'cozinha', 'titulo': 'Projeto Andreo — cozinha e closet', 'cat': 'reforma', 'label': 'Reforma', 'vclass': 'vlabel--petroleo',
     'imgs': ['andreo-cozinha-1', 'andreo-cozinha-2', 'andreo-cozinha-3', 'andreo-closet'],
     'alts': ['Cozinha reformada com ilha em pedra clara, banquetas brancas e mesa de jantar integrada — Projeto Andreo',
              'Vista frontal da cozinha planejada com marcenaria clara, pendentes pretos e janela ampla — Projeto Andreo',
              'Perspectiva elevada da cozinha em L com bancada de apoio e eletrodomésticos embutidos — Projeto Andreo',
              'Closet planejado em tons neutros claros com cabideiros, prateleiras e armário fechado — Projeto Andreo'],
     'resumo': 'Cozinha clara e funcional com armários até o teto e ilha de apoio, acompanhada de closet sob medida em paleta neutra.',
     'tags': ['Reforma', 'Cozinha', 'Closet', 'Marcenaria']},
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
    {'id': 'integrado', 'titulo': 'Apartamento Fabrícia — estar, lareira e gourmet', 'cat': 'residencial reforma', 'label': 'Residencial', 'vclass': '',
     'imgs': ['fabricia-sala-1', 'fabricia-sala-2', 'fabricia-lareira', 'fabricia-gourmet', 'fabricia-quarto'],
     'alts': ['Sala de estar com painel ripado de madeira, parede azul-petróleo e forro amadeirado — Apartamento Fabrícia',
              'Estar e jantar integrados com sofá amplo, poltronas e iluminação embutida — Apartamento Fabrícia',
              'Recanto da lareira com moldura verde-escuro, poltronas clássicas e iluminação aconchegante — Apartamento Fabrícia',
              'Varanda gourmet integrada com tijolo aparente, horta vertical e marcenaria verde — Apartamento Fabrícia',
              'Quarto infantil planejado com marcenaria em madeira, escrivaninha e nichos — Apartamento Fabrícia'],
     'resumo': 'Projeto completo de interiores integrando estar, recanto de lareira, varanda gourmet com tijolo aparente e quarto infantil.',
     'tags': ['Residencial', 'Interiores', 'Marcenaria']},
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
    {'id': 'stars', 'titulo': 'Stars ACLRD — escritório corporativo', 'cat': 'comercial', 'label': 'Comercial', 'vclass': 'vlabel--escuro',
     'imgs': ['stars-reuniao', 'stars-escritorio', 'stars-copa', 'stars-planta3d'],
     'alts': ['Sala de reuniões da Stars ACLRD com divisória de vidro, mesa oval e cadeiras laranja sobre piso de madeira',
              'Área operacional da Stars ACLRD com estações de trabalho integradas, pufes e iluminação linear',
              'Copa e bancada alta de convivência com comunicação visual vertical da marca Stars',
              'Planta humanizada em 3D apresentando a setorização completa do escritório Stars ACLRD'],
     'resumo': 'Escritório corporativo com sala de reuniões envidraçada, estações integradas, copa de convivência e identidade visual no espaço.',
     'tags': ['Comercial', 'Escritório', 'Interiores']},
    {'id': 'eleusa', 'titulo': 'Clínica Eleusa — consultório e recepção', 'cat': 'comercial', 'label': 'Comercial', 'vclass': 'vlabel--escuro',
     'imgs': ['eleusa-espera', 'eleusa-atendimento', 'eleusa-lavabo'],
     'alts': ['Recepção e sala de espera da Clínica Eleusa com ripado em madeira, balcão sob medida e jardim vertical',
              'Sala de atendimento clínico com bancada funcional, marcenaria clara e iluminação técnica',
              'Lavabo da clínica com cuba de apoio, espelho dourado e revestimento claro'],
     'resumo': 'Arquitetura comercial para saúde: recepção acolhedora com ripado de madeira, sala de atendimento ergonômica e lavabo detalhado.',
     'tags': ['Comercial', 'Consultório', 'Interiores']},
    {'id': 'analu', 'titulo': 'Analu Pães de Queijo — cafeteria', 'cat': 'comercial', 'label': 'Comercial', 'vclass': 'vlabel--escuro',
     'imgs': ['analu-mural', 'analu-balcao', 'analu-salao'],
     'alts': ['Espaço de consumo da Analu Pães de Queijo com banco estofado amarelo e mural artístico na parede',
              'Balcão de atendimento em madeira ripada com vitrine expositora e prateleiras',
              'Mesas de apoio na parede com painéis amadeirados, arandelas e banquetas amarelas'],
     'resumo': 'Layout comercial para cafeteria e loja de pães de queijo: balcão expositor em madeira ripada, área de consumo e identidade vibrante.',
     'tags': ['Comercial', 'Cafeteria', 'Interiores']},
    {'id': 'savio', 'titulo': 'Suíte, Closet e Banheiro Sávio', 'cat': 'reforma', 'label': 'Interiores', 'vclass': '',
     'imgs': ['savio-quarto-1', 'savio-quarto-2', 'savio-banheiro', 'savio-closet'],
     'alts': ['Suíte com boiserie azul-claro, cama com detalhes terracota e iluminação acolhedora — Projeto Sávio',
              'Painel de TV em madeira ripada e penteadeira integrada com espelho orgânico — Projeto Sávio',
              'Banheiro com bancada dupla, cubas de apoio, espelhos redondos e parede rosê texturizada — Projeto Sávio',
              'Closet em madeira clara com nichos, gaveteiros e iluminação funcional — Projeto Sávio'],
     'resumo': 'Interiores completos para suíte master: cabeceira com boiserie, painel ripado, closet sob medida e banheiro de cuba dupla.',
     'tags': ['Interiores', 'Suíte', 'Marcenaria']},
    {'id': 'cleonice', 'titulo': 'Residência Cleonice — estar e gourmet', 'cat': 'residencial reforma', 'label': 'Residencial', 'vclass': '',
     'imgs': ['cleonice-gourmet', 'cleonice-sala-1', 'cleonice-sala-2'],
     'alts': ['Área gourmet com churrasqueira revestida em pedra, bancada em madeira e azulejos verde-água — Projeto Cleonice',
              'Sala de estar iluminada com grandes janelas, sofás em tons claros e quadros — Projeto Cleonice',
              'Vista ampla da sala de estar com estante planejada, lareira e circulação integrada — Projeto Cleonice'],
     'resumo': 'Reorganização da área social e espaço gourmet com churrasqueira em pedra, marcenaria sob medida e aproveitamento de luz natural.',
     'tags': ['Residencial', 'Área gourmet', 'Interiores']},
    {'id': 'jose', 'titulo': 'Quarto José — interiores residenciais', 'cat': 'reforma', 'label': 'Interiores', 'vclass': '',
     'imgs': ['jose-quarto-1', 'jose-quarto-2', 'jose-quarto-3'],
     'alts': ['Dormitório em paleta neutra quente com cabeceira estofada, cortinas leves e lustre moderno — Projeto José',
              'Canto de leitura com poltrona clara, luminária de piso e cômoda sob medida — Projeto José',
              'Vista da cômoda com puxadores dourados, quadros botânicos e iluminação indireta — Projeto José'],
     'resumo': 'Dormitório acolhedor em paleta neutra quente, com iluminação indireta, canto de leitura e marcenaria atemporal.',
     'tags': ['Interiores', 'Dormitório', 'Iluminação']},
    {'id': 'silvania', 'titulo': 'Cozinha e Lavanderia Silvânia', 'cat': 'reforma', 'label': 'Reforma', 'vclass': 'vlabel--petroleo',
     'imgs': ['silvania-cozinha-1', 'silvania-cozinha-2', 'silvania-lavanderia'],
     'alts': ['Cozinha planejada com ladrilho hidráulico estampado, bancada clara e marcenaria vermelha — Projeto Silvânia',
              'Vista em L da cozinha compacta com torre quente, geladeira e armários superiores — Projeto Silvânia',
              'Lavanderia integrada e ventilada com armários altos e aproveitamento lateral — Projeto Silvânia'],
     'resumo': 'Aproveitamento inteligente de cozinha e lavanderia compactas, combinando marcenaria sob medida e revestimento decorativo.',
     'tags': ['Reforma', 'Cozinha', 'Lavanderia']},
    {'id': 'janaina', 'titulo': 'Cozinha Compacta Janaína', 'cat': 'reforma', 'label': 'Reforma', 'vclass': 'vlabel--petroleo',
     'imgs': ['janaina-cozinha-1', 'janaina-cozinha-2', 'janaina-cozinha-3'],
     'alts': ['Cozinha compacta com mesa de jantar acoplada à bancada, banco baú e cadeiras brancas — Projeto Janaína',
              'Bancada em madeira clara com armários brancos, nicho para micro-ondas e prateleira superior — Projeto Janaína',
              'Circulação otimizada da cozinha com prateleiras estreitas para temperos e horta interna — Projeto Janaína'],
     'resumo': 'Solução prática para cozinha estreita: mesa integrada com banco baú, bancada em madeira e prateleiras de apoio.',
     'tags': ['Reforma', 'Cozinha', 'Apartamento']},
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
MISSAO_FAQ = {'p': 'Por que o investimento costuma ser mais acessível?',
              'r': '<p>A Base Jr. é uma associação civil sem fins lucrativos (Lei nº 13.267/2016): os recursos são reinvestidos na formação dos estudantes e na estrutura da organização, mantendo revisão técnica de profissionais habilitados.</p>'}

SERVICOS = [
 {
  'slug': 'projeto-de-casa', 'valor': 'projeto-de-casa', 'icone': 'house',
  'menu': 'Projeto de casa', 'menu_desc': 'Projeto arquitetônico do estudo à aprovação',
  'card': 'Projeto arquitetônico da sua casa: planta, imagens 3D e projeto para aprovação na Prefeitura.',
  'title': 'Projeto de Casa em Santa Maria | Base Jr. – UFSM',
  'description': 'Projeto arquitetônico residencial em Santa Maria: planta, imagens 3D e aprovação na Prefeitura, por estudantes da UFSM com RRT/ART.',
  'eyebrow': 'Arquitetura residencial',
  'h1': 'Projeto de casa em Santa Maria',
  'variantes': {'arquitetonico': 'Projeto arquitetônico residencial em Santa Maria', 'sobrado': 'Projeto de sobrado em Santa Maria',
                'casa-terrea': 'Projeto de casa térrea em Santa Maria', 'planta': 'Planta de casa sob medida em Santa Maria',
                'construcao': 'Projeto para construção de casa em Santa Maria', 'engenharia': 'Projeto arquitetônico e engenharia residencial em Santa Maria'},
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
    {'p': 'Quanto custa um projeto de casa?', 'r': '<p>O investimento depende da área prevista, da complexidade e do escopo contratado (estudo, imagens 3D, projeto legal para aprovação). Após o primeiro contato e o levantamento das informações iniciais, enviamos uma proposta personalizada por escrito com escopo, prazo e valor.</p>'},
    {'p': 'Se o projeto é feito por estudantes, quem é o responsável técnico?', 'r': '<p>O projeto é desenvolvido por estudantes de Arquitetura e Urbanismo e Engenharia Civil da UFSM e revisado por profissionais legalmente habilitados parceiros (arquiteto/CAU e engenheiro/CREA), que emitem RRT ou ART quando o escopo exige, conforme a Lei nº 13.267/2016.</p>'},
    {'p': 'O projeto já sai pronto para aprovar na Prefeitura?', 'r': '<p>Quando o projeto legal está incluído no escopo contratado, entregamos a documentação no formato exigido pela Prefeitura de Santa Maria e orientamos o protocolo. Taxas municipais e prazos de análise dependem exclusivamente do órgão público.</p>'},
    {'p': 'Em quanto tempo o projeto fica pronto?', 'r': '<p>O prazo varia conforme a área, o escopo e a agilidade nas rodadas de aprovação de cada etapa. O cronograma previsto consta por escrito na proposta antes da contratação.</p>'},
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
  'title': 'Projeto de Reforma e Interiores em Santa Maria | Base Jr.',
  'description': 'Projeto de reforma e interiores em Santa Maria: cozinha, banheiro, sala e apartamento com 3D, detalhamento e plano de reforma NBR 16280.',
  'eyebrow': 'Reforma e interiores',
  'h1': 'Projeto de reforma em Santa Maria',
  'variantes': {'interiores': 'Projeto de interiores em Santa Maria', 'cozinha': 'Projeto de reforma de cozinha em Santa Maria',
                'banheiro': 'Projeto de reforma de banheiro em Santa Maria', 'apartamento': 'Projeto de reforma de apartamento em Santa Maria',
                'plano-de-reforma': 'Plano de reforma para apartamento em Santa Maria', 'nbr-16280': 'Plano de reforma (NBR 16280) em Santa Maria'},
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
    {'p': 'Quanto custa um projeto de interiores?', 'r': '<p>O valor depende da quantidade de ambientes e do nível de detalhamento desejado (layout, marcenaria, iluminação, revestimentos). Após entender o espaço, enviamos uma proposta detalhada por escrito.</p>'},
    {'p': 'Quanto tempo leva?', 'r': '<p>O prazo depende da quantidade de ambientes e da complexidade da reforma, sendo informado por escrito na proposta antes do início.</p>'},
    MISSAO_FAQ],
  'wa': 'Olá! Vim pela página de Reforma e interiores no site da Base Jr e quero um orçamento.',
  'og': 'reforma-e-interiores',
 },
 {
  'slug': 'projeto-comercial', 'valor': 'projeto-comercial', 'icone': 'store',
  'menu': 'Projeto comercial', 'menu_desc': 'Loja, restaurante, escritório e fachada',
  'card': 'Fachada e interiores de lojas, restaurantes, consultórios e escritórios que atraem clientes.',
  'title': 'Projeto de Arquitetura Comercial em Santa Maria | Base Jr.',
  'description': 'Projeto de fachada e interiores para loja, restaurante, consultório e escritório em Santa Maria. Layout funcional, identidade no espaço e imagens 3D.',
  'eyebrow': 'Arquitetura comercial',
  'h1': 'Projeto de arquitetura comercial em Santa Maria',
  'variantes': {'loja': 'Projeto de loja em Santa Maria', 'fachada': 'Projeto de fachada comercial em Santa Maria',
                'restaurante': 'Projeto de restaurante e lancheria em Santa Maria', 'escritorio': 'Projeto de escritório em Santa Maria',
                'consultorio': 'Projeto de consultório em Santa Maria', 'clinica': 'Projeto de clínica e consultório em Santa Maria'},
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
    {'p': 'Quanto custa?', 'r': '<p>O valor depende da área do ponto comercial e dos entregáveis escolhidos (fachada, interiores, detalhamento e eventual aprovação). Enviamos proposta por escrito após a conversa inicial.</p>'},
    MISSAO_FAQ],
  'wa': 'Olá! Vim pela página de Projeto comercial no site da Base Jr e quero um orçamento para o meu negócio.',
  'og': 'projeto-comercial',
 },
 {
  'slug': 'regularizacao-de-imovel', 'valor': 'regularizacao', 'icone': 'doc',
  'menu': 'Regularização de imóvel', 'menu_desc': 'Aprovação de projeto na Prefeitura',
  'card': 'Levantamento, projeto e responsável técnico para regularizar e aprovar seu imóvel na Prefeitura.',
  'title': 'Regularização de Imóvel em Santa Maria | Base Jr. (UFSM)',
  'description': 'Regularização de casa ou ampliação em Santa Maria: análise documental, levantamento no local e projeto com responsável técnico (ART/RRT).',
  'eyebrow': 'Aprovação e regularização',
  'h1': 'Regularização de imóvel em Santa Maria',
  'variantes': {'aprovacao': 'Aprovação de projeto na Prefeitura de Santa Maria', 'ampliacao': 'Regularização de ampliação em Santa Maria',
                'casa': 'Regularização de casa em Santa Maria', 'habite-se': 'Regularização de imóvel e habite-se em Santa Maria',
                'prefeitura': 'Aprovação e regularização na Prefeitura de Santa Maria'},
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
    {'p': 'Quanto custa regularizar um imóvel em Santa Maria?', 'r': '<p>O valor depende da área, da situação documental e das exigências do imóvel. Além do projeto, há taxas municipais e posteriores custos de cartório, pagos diretamente aos órgãos competentes. Na proposta deixamos claro o que está incluído no nosso escopo.</p>'},
    {'p': 'Quanto tempo demora?', 'r': '<p>O prazo da etapa da Base Jr. (levantamento e projeto) é definido por escrito na proposta. O tempo de análise e emissão de documentos pela Prefeitura e pelo Registro de Imóveis varia conforme os órgãos públicos.</p>'},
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
  'title': 'Projeto Elétrico e Hidrossanitário em Santa Maria | Base Jr.',
  'description': 'Projetos elétrico e hidrossanitário em Santa Maria para casas e pequenos comércios, conforme normas ABNT e com ART de engenheiro.',
  'eyebrow': 'Projetos complementares',
  'h1': 'Projeto elétrico e hidrossanitário em Santa Maria',
  'variantes': {'eletrico': 'Projeto elétrico residencial em Santa Maria', 'hidrossanitario': 'Projeto hidrossanitário em Santa Maria',
                'hidraulico': 'Projeto hidráulico residencial em Santa Maria', 'engenharia-civil': 'Projetos de engenharia civil e complementares em Santa Maria',
                'complementares': 'Projetos complementares elétrico e hidrossanitário em Santa Maria'},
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
    {'p': 'Quanto custa?', 'r': '<p>Depende da área construída e da quantidade de pontos e sistemas previstos. Após analisar a planta arquitetônica, enviamos a proposta por escrito com prazo e valor.</p>'},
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
    {'slug': 'quanto-custa-construir-casa-santa-maria', 'titulo': 'Quanto custa construir uma casa em Santa Maria? O CUB-RS explicado', 'seo_title': 'Quanto Custa Construir em Santa Maria (CUB-RS)',
     'resumo': 'Valores oficiais do CUB-RS por padrão de acabamento, exemplos de 70 a 150 m² e o que fica de fora da conta.',
     'data': '2026-12-11', 'data_fmt': '11 de dezembro de 2026', 'leitura': '6 min', 'img': 'amabile-area-gourmet', 'cat': 'Custos de obra',
     'autor': 'Equipe Base Jr. (UFSM)', 'og': 'calculadora'},
    {'slug': 'precisa-de-projeto-para-reformar', 'titulo': 'Preciso de projeto para reformar? Quando a reforma exige ART/RRT e aprovação', 'seo_title': 'Precisa de Projeto para Reformar? NBR 16280',
     'resumo': 'O que diz a NBR 16280 para apartamentos, quando a Prefeitura entra na história e como evitar dor de cabeça.',
     'data': '2026-12-11', 'data_fmt': '11 de dezembro de 2026', 'leitura': '5 min', 'img': 'cozinha-reforma-depois-2', 'cat': 'Reforma',
     'autor': 'Equipe Base Jr. (UFSM)', 'og': 'reforma-e-interiores'},
    {'slug': 'metodos-construtivos-inovadores-como-a-tecnologia-esta-revolucionando-o-mercado-da-construcao-civil',
     'titulo': 'Métodos construtivos inovadores: como a tecnologia transforma a construção civil',
     'seo_title': 'Métodos Construtivos Inovadores na Obra',
     'resumo': 'Conheça Steel Frame, Wood Frame, construção modular off-site e painéis EPS, suas vantagens e como escolher o método certo no projeto da sua obra.',
     'data': '2026-10-03', 'data_fmt': '3 de outubro de 2026', 'leitura': '4 min', 'img': 'casa-sandra-carlos-fachada', 'cat': 'Construção',
     'autor': 'Equipe Base Jr. (UFSM)', 'og': 'projeto-de-casa',
     'cta_titulo': 'Está planejando construir e quer escolher o melhor sistema?',
     'cta_texto': 'Converse com nossa equipe sobre o seu terreno, prazo e orçamento para definir o projeto arquitetônico ideal.',
     'cta_href': 'projeto-de-casa.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Quando pensamos em construir ou reformar, a primeira imagem costuma ser a alvenaria tradicional com tijolos, cimento e prazos longos. Hoje, novos métodos construtivos oferecem alternativas mais rápidas, limpas e previsíveis — desde que escolhidos com estudo técnico no projeto.</p>
<p>O setor da Engenharia Civil e da Arquitetura passa por uma transformação impulsionada por sistemas industrializados. Mais do que tendência, essas metodologias respondem a demandas reais por agilidade, redução de desperdício e desempenho térmico.</p>
<h2>1. Steel Frame e Wood Frame: construção a seco</h2>
<p>Um dos maiores avanços do mercado está nos sistemas construtivos a seco, como o <strong>Light Steel Frame</strong> (perfis de aço galvanizado leve) e o <strong>Wood Frame</strong> (estruturas em madeira tratada). Em vez de erguer paredes bloco por bloco, a estrutura é montada com perfis calculados e fechada com placas específicas, como cimentícias e drywall.</p>
<ul>
  <li><strong>Agilidade de execução:</strong> a montagem racionalizada reduz significativamente o tempo de canteiro em comparação à alvenaria convencional.</li>
  <li><strong>Precisão e menos desperdício:</strong> por ser um sistema industrializado, o quantitativo de materiais é calculado com maior exatidão.</li>
  <li><strong>Menos entulho e consumo de água:</strong> canteiro mais limpo e menor geração de resíduos.</li>
</ul>
<h2>2. Construção off-site e modular: obra feita em fábrica</h2>
<p>Na construção <strong>off-site</strong> (ou modular), módulos inteiros — muitas vezes já com tubulações, fiação elétrica e acabamentos — são produzidos em ambiente industrial controlado e transportados para montagem no terreno.</p>
<ul>
  <li><strong>Controle de qualidade:</strong> a produção em fábrica protege materiais contra chuva e variações climáticas, reduzindo atrasos no cronograma.</li>
  <li><strong>Maior previsibilidade financeira:</strong> padronização e controle diminuem o risco de custos inesperados na execução.</li>
</ul>
<h2>3. Concreto PVC e painéis EPS: leveza e conforto térmico</h2>
<p>Sistemas com painéis de <strong>EPS (poliestireno expandido)</strong> ou fôrmas em PVC preenchidas com concreto combinam resistência mecânica com facilidade de manuseio e montagem.</p>
<ul>
  <li><strong>Conforto térmico e acústico:</strong> o EPS atua como isolante, ajudando a manter a temperatura interna mais estável e reduzindo a demanda por climatização artificial.</li>
  <li><strong>Alívio de cargas:</strong> vedações mais leves podem reduzir esforços sobre a fundação, dependendo das condições do solo.</li>
</ul>
<h2>Qual método é ideal para o seu projeto?</h2>
<p>Não existe um método universalmente superior. A escolha técnica depende de quatro fatores analisados ainda no estudo inicial:</p>
<ul>
  <li>características topográficas e do solo do terreno;</li>
  <li>orçamento disponível e mão de obra qualificada na região;</li>
  <li>necessidades de prazo do proprietário;</li>
  <li>estilo arquitetônico e desempenho desejados.</li>
</ul>
<p>Adotar uma tecnologia moderna sem estudo prévio pode gerar incompatibilidades e custos extras. Por isso, o planejamento integrado — incluindo <a href="../blog/o-sucesso-da-sua-obra-depende-do-bim-o-que-e-e-como-ele-evita-problemas.html">modelagem BIM</a>, <a href="../projeto-de-casa.html">projeto arquitetônico bem detalhado</a> e referência inicial de custos pela <a href="../calculadora-custo-de-obra.html">estimativa CUB-RS</a> — é o caminho mais seguro para decidir com clareza antes da obra.</p>'''},
    {'slug': 'aproveitamento-de-espacos-solucoes-inteligentes-para-apartamentos-compactos-e-estudios',
     'titulo': 'Aproveitamento de espaços: soluções inteligentes para apartamentos compactos e estúdios',
     'seo_title': 'Apartamentos Compactos: Como Aproveitar Espaços',
     'resumo': 'Veja como layout integrado, móveis multifuncionais, iluminação e marcenaria planejada transformam apartamentos compactos e estúdios em espaços amplos.',
     'data': '2026-05-26', 'data_fmt': '26 de maio de 2026', 'leitura': '4 min', 'img': 'janaina-cozinha-1', 'cat': 'Reforma e interiores',
     'autor': 'Arthur Goulart · Base Jr.', 'og': 'reforma-e-interiores',
     'cta_titulo': 'Quer aproveitar melhor cada metro do seu apartamento?',
     'cta_texto': 'Planejamos layout, marcenaria sob medida, iluminação e revestimentos para transformar espaços compactos com funcionalidade.',
     'cta_href': 'reforma-e-interiores.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Morar em um apartamento compacto ou estúdio é a realidade de muitos estudantes, jovens profissionais e famílias que priorizam localização e praticidade. Quando existe um projeto inteligente, poucos metros quadrados entregam conforto, organização e sensação real de amplitude.</p>
<h2>O problema nem sempre é a metragem</h2>
<p>Muita gente atribui o desconforto exclusivamente ao tamanho do imóvel, mas na prática o problema costuma estar na distribuição. Móveis desproporcionais, circulação travada e excesso de informação visual pesam no ambiente. Ajustes de projeto fazem grande diferença:</p>
<ul>
  <li>reposicionar mobiliário liberando fluxos de passagem;</li>
  <li>integrar ambientes compatíveis;</li>
  <li>otimizar a iluminação natural e artificial;</li>
  <li>aproveitar paredes verticalmente com marcenaria;</li>
  <li>escolher soluções multifuncionais.</li>
</ul>
<h2>Móveis multifuncionais ampliam o uso diário</h2>
<p>Em imóveis compactos, cada centímetro conta. Camas com gavetões, mesas retráteis, bancos-baú e sofás bem dimensionados deixam de ser improviso e passam a organizar a rotina, reduzindo excessos soltos pelo ambiente.</p>
<h2>Ambientes integrados trazem leveza</h2>
<p>A integração entre sala e cozinha melhora a circulação e multiplica a entrada de luz natural. Com menos barreiras visuais, o espaço ganha continuidade e parece mais amplo sem aumentar a área construída.</p>
<h2>Iluminação e paleta fazem diferença na percepção</h2>
<p>Uma iluminação mal distribuída deixa qualquer ambiente menor e cansativo. Em projetos compactos, costuma funcionar bem:</p>
<ul>
  <li>maximizar o aproveitamento da <a href="../blog/iluminacao-e-ventilacao-natural-sao-essenciais-em-qualquer-projeto.html">luz natural</a>;</li>
  <li>priorizar tons claros nas superfícies principais;</li>
  <li>evitar excesso de elementos escuros em blocos fechados;</li>
  <li>posicionar espelhos de forma estratégica para refletir luz e profundidade.</li>
</ul>
<h2>Organização faz parte do projeto</h2>
<p>Nichos, armários planejados até o teto e prateleiras sob medida aproveitam áreas normalmente desperdiçadas. O objetivo não é lotar o imóvel de móveis, mas criar armazenamento inteligente para manter as superfícies livres no dia a dia.</p>
<h2>Planejar antes evita gastos desnecessários</h2>
<p>Sair comprando móveis antes de pensar o espaço como um todo costuma gerar peças desproporcionais, circulação apertada e dinheiro mal aproveitado. Em apartamentos de condomínio, se houver quebra de parede ou mudança de instalações, lembre-se também de verificar as regras do síndico e o <a href="../blog/precisa-de-projeto-para-reformar.html">plano de reforma (NBR 16280)</a>.</p>
<p>Com um <a href="../reforma-e-interiores.html">projeto de reforma e interiores</a> pensado para a sua rotina, um apartamento compacto ganha identidade, conforto e praticidade reais.</p>'''},
    {'slug': 'patologias-da-construcao-como-identificar-e-tratar-infiltracoes-e-fissuras-antes-que-virem-problemas-graves',
     'titulo': 'Patologias da construção: como identificar infiltrações e fissuras antes que se agravem',
     'seo_title': 'Infiltrações e Fissuras: Patologias na Obra',
     'resumo': 'Entenda o que são patologias da construção, os sinais de alerta de infiltrações e fissuras e por que tratar a causa evita prejuízos maiores no imóvel.',
     'data': '2026-05-21', 'data_fmt': '21 de maio de 2026', 'leitura': '5 min', 'img': None, 'cat': 'Engenharia e manutenção',
     'autor': 'Arthur Goulart · Base Jr.', 'og': 'reforma-e-interiores',
     'cta_titulo': 'Vai reformar e precisa planejar a solução técnica do imóvel?',
     'cta_texto': 'Converse com nossa equipe sobre projetos de reforma e instalações para corrigir problemas com segurança e planejamento.',
     'cta_href': 'reforma-e-interiores.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Uma mancha pequena de umidade ou uma fissura perto da janela raramente surgem por acaso. Na construção civil, esses sinais costumam ser os primeiros alertas de falhas internas — e quanto antes forem diagnosticados, menor o custo de correção.</p>
<h2>O que são patologias da construção?</h2>
<p>Patologias construtivas são defeitos ou manifestações de desgaste que surgem na edificação ao longo do tempo. Elas podem ter origens variadas:</p>
<ul>
  <li>falhas durante a execução da obra;</li>
  <li>erros ou ausência de projetos técnicos;</li>
  <li>escolha de materiais inadequados ao uso;</li>
  <li>falta de manutenção preventiva;</li>
  <li>ação contínua da umidade e das variações climáticas.</li>
</ul>
<h2>Infiltração: o problema que começa escondido</h2>
<p>A infiltração costuma evoluir de forma silenciosa até atingir camadas profundas da parede ou da estrutura. Fique atento a sinais recorrentes:</p>
<ul>
  <li>manchas escuras ou amareladas na parede e no teto;</li>
  <li>bolhas na pintura ou reboco descascando;</li>
  <li>mofo e odor persistente de umidade;</li>
  <li>goteiras após chuvas ou próximo a áreas molhadas.</li>
</ul>
<p>Em muitos casos, a origem não está exatamente onde a mancha aparece: um vazamento em tubulação ou uma falha de impermeabilização pode espalhar a água por outros cômodos. Quando ignorada, a infiltração compromete a durabilidade, favorece a corrosão de armaduras do concreto, traz riscos respiratórios pelo mofo e encarece o reparo futuro.</p>
<h2>Fissuras: quando a estrutura pede avaliação</h2>
<p>Nem toda fissura representa risco estrutural imediato, mas todas merecem observação:</p>
<ul>
  <li><strong>Menos preocupantes (em geral):</strong> muito finas, superficiais no revestimento e estabilizadas ao longo do tempo.</li>
  <li><strong>Exigem atenção técnica imediata:</strong> rachaduras inclinadas, aberturas mais largas, fissuras que crescem com o tempo, marcas próximas a pilares e vigas ou portas e janelas que passaram a travar.</li>
</ul>
<h2>O erro mais comum: apenas mascarar o sintoma</h2>
<p>Passar tinta nova sobre uma parede úmida ou cobrir uma fissura ativa apenas com massa corrida faz o problema retornar pouco tempo depois, porque a causa permanece intacta. O primeiro passo eficaz é sempre diagnosticar a origem — seja ela impermeabilização, tubulação ou movimentação estrutural.</p>
<h2>Prevenção na reforma e nas instalações</h2>
<p>Inspeções periódicas preservam a vida útil e o valor do imóvel. Quando chega a hora de intervir, contar com <a href="../projeto-eletrico-e-hidrossanitario.html">projetos hidrossanitários e elétricos bem dimensionados</a> e um <a href="../reforma-e-interiores.html">projeto de reforma planejado</a> evita novos improvisos e retrabalhos na edificação.</p>'''},
    {'slug': 'seu-imovel-esta-regularizado-entenda-os-riscos-de-ignorar-essa-etapa-e-porque-regularizar',
     'titulo': 'Seu imóvel está regularizado? Entenda os riscos de ignorar essa etapa',
     'seo_title': 'Seu Imóvel Está Regularizado? Riscos e Passos',
     'resumo': 'Construiu ou ampliou sem aprovação? Entenda os riscos de manter um imóvel irregular para venda, financiamento ou inventário e como funciona o processo.',
     'data': '2026-05-10', 'data_fmt': '10 de maio de 2026', 'leitura': '4 min', 'img': None, 'cat': 'Regularização',
     'autor': 'André Macagnan · Base Jr.', 'og': 'regularizacao-de-imovel',
     'cta_titulo': 'Precisa regularizar casa ou ampliação em Santa Maria?',
     'cta_texto': 'Fazemos o levantamento no local e o projeto de regularização para a Prefeitura, com responsabilidade técnica (ART/RRT).',
     'cta_href': 'regularizacao-de-imovel.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Muita gente acredita que ter uma casa construída significa que o imóvel está regularizado. Na prática, ampliações não registradas, obras sem projeto aprovado e documentos desatualizados são comuns — e costumam aparecer justamente na hora de vender, financiar ou fazer inventário.</p>
<h2>1. O que significa ter um imóvel regularizado</h2>
<p>Um imóvel regularizado é aquele cuja construção real corresponde ao que está aprovado na Prefeitura e averbado na matrícula do Cartório de Registro de Imóveis. Além de cumprir exigências legais, manter a documentação em dia protege o patrimônio e facilita negociações futuras.</p>
<h2>2. Os riscos de manter um imóvel irregular</h2>
<p>Deixar a regularização para depois pode gerar prejuízos práticos e financeiros:</p>
<ul>
  <li><strong>Impedimentos na venda e no financiamento:</strong> bancos e compradores costumam exigir a área construída aprovada e averbada na matrícula.</li>
  <li><strong>Multas e notificações:</strong> construções ou ampliações sem licença ficam sujeitas a fiscalização, multas e exigências de adequação pelo município.</li>
  <li><strong>Desvalorização patrimonial:</strong> pendências documentais reduzem a liquidez e o valor negociado do imóvel.</li>
  <li><strong>Travas em inventários e reformas:</strong> partilhas entre herdeiros e novas aprovações ficam mais lentas quando a base documental está defasada.</li>
</ul>
<h2>3. Regularização vai além de papelada</h2>
<p>Para regularizar uma construção existente, normalmente é necessário realizar o <strong>levantamento métrico no local</strong> e elaborar plantas baixas, cortes e fachadas fiéis à realidade construída, verificando a conformidade com o Plano Diretor e o Código de Obras. Dependendo do caso e das exigências municipais, projetos complementares também podem ser requeridos.</p>
<h2>4. Planejamento técnico evita atrasos e retrabalho</h2>
<p>Cada imóvel tem histórico próprio de matrícula, IPTU e intervenções anteriores. Um levantamento impreciso ou uma documentação incompleta gera exigências sucessivas e prolonga o processo. Consultar previamente a <a href="../blog/quais-documentos-sao-obrigatorios-para-construir-ou-reformar-um-imovel.html">lista de documentos obrigatórios</a> ajuda a organizar as etapas com segurança.</p>
<h2>5. Regularização também é valorização</h2>
<p>Agir preventivamente evita correr contra o tempo quando surge uma proposta de compra ou necessidade de financiamento. Com a matrícula atualizada e o projeto aprovado com responsável técnico (ART/RRT), o imóvel ganha segurança jurídica e maior confiança no mercado.</p>
<p>Na Base Jr., apoiamos proprietários em Santa Maria e região no levantamento técnico e no projeto arquitetônico para a Prefeitura. Conheça os detalhes do nosso serviço de <a href="../regularizacao-de-imovel.html">regularização de imóvel em Santa Maria</a>.</p>'''},
    {'slug': 'o-sucesso-da-sua-obra-depende-do-bim-o-que-e-e-como-ele-evita-problemas',
     'titulo': 'O sucesso da sua obra depende do BIM: o que é e como ele evita problemas',
     'seo_title': 'O Que É BIM e Como Ele Evita Erros na Obra',
     'resumo': 'Entenda o que é BIM (Building Information Modeling), como a modelagem integrada evita conflitos entre projetos e traz previsibilidade de custo e prazo.',
     'data': '2026-04-15', 'data_fmt': '15 de abril de 2026', 'leitura': '5 min', 'img': 'stars-planta3d', 'cat': 'Engenharia e projeto',
     'autor': 'André Macagnan · Base Jr.', 'og': 'projeto-de-casa',
     'cta_titulo': 'Quer planejar sua obra com mais previsibilidade antes de construir?',
     'cta_texto': 'Desenvolvemos projetos arquitetônicos e complementares integrados para reduzir imprevistos no canteiro.',
     'cta_href': 'projeto-de-casa.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Atrasos, gastos inesperados e retrabalhos na obra raramente acontecem por acaso: quase sempre decorrem de falhas de compatibilização e decisões tomadas sem visão completa do projeto. É nesse cenário que o BIM se destaca.</p>
<h2>1. O que é BIM e por que ele muda o projeto</h2>
<p><strong>BIM (Building Information Modeling)</strong> é uma metodologia que cria um modelo digital inteligente da edificação reunindo informações geométricas e técnicas em um único ambiente. Diferente de desenhos isolados em 2D, ele permite visualizar a construção em 3D com dados reais de dimensões, elementos e relações entre componentes — reduzindo incertezas antes de a obra começar.</p>
<h2>2. O levantamento preciso como ponto de partida</h2>
<p>Sem dados confiáveis do terreno ou do imóvel existente, nenhum modelo digital entrega bons resultados. Em reformas e regularizações, o levantamento detalhado de medidas e condições reais dá origem a plantas e cortes fiéis, que alimentam o modelo com precisão e evitam surpresas durante a execução.</p>
<h2>3. Fim dos conflitos entre disciplinas</h2>
<p>Um dos problemas mais frequentes no canteiro é descobrir tarde demais que uma tubulação cruza um elemento estrutural ou que pontos elétricos conflitam com o mobiliário. Ao integrar arquitetura e instalações no ambiente digital — etapa conhecida como <a href="../blog/a-importancia-da-compatibilizacao-de-projetos.html">compatibilização de projetos</a> —, essas interferências são identificadas e corrigidas ainda no escritório.</p>
<h2>4. Menos surpresas no orçamento</h2>
<p>Um modelo estruturado facilita o levantamento mais fiel de quantitativos e especificações, permitindo comparar propostas de fornecedores com base em um mesmo escopo e reduzindo desperdícios por compras mal estimadas.</p>
<h2>5. Mais controle sobre etapas e prazos</h2>
<p>Quando o projeto define soluções com clareza, a sequência de execução flui com menos paradas para resolver dúvidas técnicas de última hora, ajudando a manter o cronograma mais organizado.</p>
<h2>6. Simular antes de executar</h2>
<p>Testar opções de layout, iluminação e soluções construtivas no ambiente digital é muito mais econômico e seguro do que demolir ou refazer partes da obra pronta. Conheça como aplicamos esse planejamento em nossos <a href="../projeto-de-casa.html">projetos residenciais</a> e <a href="../projeto-eletrico-e-hidrossanitario.html">projetos complementares</a>.</p>'''},
    {'slug': 'quais-documentos-sao-obrigatorios-para-construir-ou-reformar-um-imovel',
     'titulo': 'Quais documentos são obrigatórios para construir ou reformar um imóvel',
     'seo_title': 'Documentos Obrigatórios para Construir e Reformar',
     'resumo': 'Guia prático dos documentos exigidos antes, durante e depois da obra: matrícula, ART/RRT, alvará, plano de reforma NBR 16280, habite-se e averbação.',
     'data': '2025-12-18', 'data_fmt': '18 de dezembro de 2025', 'leitura': '5 min', 'img': None, 'cat': 'Regularização',
     'autor': 'Rhomulo Maia · Base Jr.', 'og': 'regularizacao-de-imovel',
     'cta_titulo': 'Precisa aprovar ou regularizar a documentação técnica do seu imóvel?',
     'cta_texto': 'A Base Jr. elabora o projeto legal e de regularização com RRT/ART de profissionais habilitados em Santa Maria.',
     'cta_href': 'regularizacao-de-imovel.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Antes de assentar o primeiro tijolo — ou iniciar uma reforma relevante —, a regularização documental é o que protege seu investimento contra multas, embargos e impedimentos futuros em vendas ou financiamentos.</p>
<h2>1. Documentação da propriedade</h2>
<p>Antes de projetar, é necessário comprovar a titularidade e a situação registral do terreno ou imóvel:</p>
<ul>
  <li><strong>Matrícula atualizada do imóvel:</strong> emitida pelo Cartório de Registro de Imóveis, reúne o histórico legal da propriedade e é requisito básico para aprovações.</li>
  <li><strong>Escritura pública:</strong> comprova a transferência de propriedade em aquisições recentes (enquanto a averbação definitiva é concluída).</li>
</ul>
<h2>2. Projetos e responsabilidade técnica</h2>
<p>Obras e reformas com intervenção técnica exigem projetos assinados por profissionais legalmente habilitados:</p>
<ul>
  <li><strong>Projeto arquitetônico aprovado:</strong> elaborado conforme o Plano Diretor e o Código de Obras municipal.</li>
  <li><strong>ART ou RRT:</strong> a <strong>ART</strong> (Anotação de Responsabilidade Técnica) é emitida por engenheiro registrado no CREA; o <strong>RRT</strong> (Registro de Responsabilidade Técnica) é emitido por arquiteto registrado no CAU. Esses registros identificam quem responde tecnicamente pelo projeto e pela execução.</li>
</ul>
<h2>3. Licenças municipais e ambientais</h2>
<ul>
  <li><strong>Alvará de Construção ou de Reforma:</strong> autorização da Prefeitura atestando que o projeto atende às regras de uso e ocupação do solo antes do início físico da obra.</li>
  <li><strong>Licença ambiental (quando aplicável):</strong> exigida em lotes com vegetação protegida, áreas de preservação ou proximidade de recursos hídricos.</li>
</ul>
<h2>4. Documentos específicos para reformas em condomínios</h2>
<p>Em apartamentos e salas comerciais de condomínio, a norma <strong>ABNT NBR 16280</strong> exige procedimentos próprios antes de iniciar intervenções que alterem paredes, pisos com impacto ou instalações (veja mais no nosso <a href="../blog/precisa-de-projeto-para-reformar.html">guia sobre reforma e NBR 16280</a>):</p>
<ul>
  <li><strong>Plano de reforma:</strong> documento detalhando o escopo das intervenções e cuidados com os sistemas do prédio.</li>
  <li><strong>Autorização do síndico:</strong> concedida após apresentação do plano de reforma acompanhado de ART ou RRT.</li>
</ul>
<h2>5. Pós-obra: regularização final do patrimônio</h2>
<p>O processo legal só se conclui depois da obra pronta:</p>
<ul>
  <li><strong>Habite-se (Certificado de Conclusão de Obra):</strong> emitido pela Prefeitura após vistoria confirmando a execução conforme o projeto aprovado.</li>
  <li><strong>CND do INSS:</strong> certidão que comprova a regularidade das contribuições previdenciárias vinculadas à obra.</li>
  <li><strong>Averbação na matrícula:</strong> registro da construção ou ampliação no Cartório de Registro de Imóveis, indispensável para venda financiada e segurança patrimonial.</li>
</ul>
<p>Para organizar toda a jornada em ordem, baixe também o <a href="../checklist-antes-de-construir.html">Checklist: 10 passos antes de construir em Santa Maria</a> ou fale conosco sobre <a href="../regularizacao-de-imovel.html">regularização de imóvel</a>.</p>'''},
    {'slug': 'a-importancia-da-compatibilizacao-de-projetos',
     'titulo': 'A importância da compatibilização de projetos na construção civil',
     'seo_title': 'A Importância da Compatibilização de Projetos',
     'resumo': 'Entenda o que é compatibilização de projetos (arquitetônico, estrutural, elétrico e hidrossanitário) e como ela evita quebra-quebra e atrasos na obra.',
     'data': '2025-12-17', 'data_fmt': '17 de dezembro de 2025', 'leitura': '4 min', 'img': None, 'cat': 'Projetos complementares',
     'autor': 'Rhomulo Maia · Base Jr.', 'og': 'projeto-eletrico-e-hidrossanitario',
     'cta_titulo': 'Precisa compatibilizar projetos elétrico e hidrossanitário?',
     'cta_texto': 'Elaboramos projetos complementares integrados ao arquitetônico, conforme normas ABNT e com ART de engenheiro.',
     'cta_href': 'projeto-eletrico-e-hidrossanitario.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Um bom projeto vai além de plantas isoladas de arquitetura ou engenharia. No canteiro de obras, um dos maiores geradores de atraso e custo extra é o conflito entre disciplinas — e a compatibilização de projetos existe justamente para resolver essas interferências antes da execução.</p>
<h2>1. O que é compatibilização de projetos?</h2>
<p>Compatibilizar significa sobrepor e analisar em conjunto todos os projetos técnicos da edificação — <strong>arquitetônico</strong>, <strong>estrutural</strong>, <strong>elétrico</strong>, <strong>hidrossanitário</strong> e demais instalações — para verificar se todas as soluções convivem sem choques físicos ou funcionais.</p>
<ul>
  <li><strong>Interferências físicas:</strong> tubulações de esgoto ou dutos cruzando vigas e pilares estruturais.</li>
  <li><strong>Falhas de dimensionamento:</strong> shafts, aberturas em lajes ou pontos técnicos incompatíveis com o espaço previsto na arquitetura.</li>
  <li><strong>Conflitos de uso:</strong> luminárias, tomadas ou pontos hidráulicos desalinhados com marcenaria e equipamentos.</li>
</ul>
<h2>2. Impacto direto em custo e cronograma</h2>
<p>Descobrir uma colisão durante a execução costuma obrigar a equipe a quebrar alvenaria, refazer instalações ou paralisar a obra para esperar uma nova solução técnica. Quando os projetos são compatibilizados antecipadamente:</p>
<ul>
  <li>reduz-se drasticamente o quebra-quebra e o descarte de entulho;</li>
  <li>otimiza-se a passagem de tubulações em shafts e prumadas;</li>
  <li>o cronograma flui com menos paradas por improvisos;</li>
  <li>o custo executado permanece mais fiel ao orçamento planejado.</li>
</ul>
<h2>3. O papel do BIM na detecção de conflitos</h2>
<p>Com o uso de <a href="../blog/o-sucesso-da-sua-obra-depende-do-bim-o-que-e-e-como-ele-evita-problemas.html">modelagem BIM</a>, as disciplinas são integradas em um modelo virtual 3D capaz de sinalizar interferências (<em>clash detection</em>) ainda na etapa de projeto. Assim, arquitetos e engenheiros decidem a melhor alternativa antes do início da escavação.</p>
<h2>4. Manutenção mais simples pós-ocupação</h2>
<p>O ganho continua depois da entrega das chaves: shafts e caixas de inspeção bem posicionados facilitam inspeções e manutenções futuras sem exigir grandes quebras em pisos e paredes.</p>
<p>Vai construir ou reformar? Conheça nossos <a href="../projeto-eletrico-e-hidrossanitario.html">projetos elétrico e hidrossanitário em Santa Maria</a> compatibilizados com o <a href="../projeto-de-casa.html">projeto arquitetônico</a>.</p>'''},
    {'slug': 'como-o-layout-do-seu-espaco-pode-aumentar-suas-vendas',
     'titulo': 'Como o layout do seu espaço comercial pode aumentar suas vendas',
     'seo_title': 'Como o Layout Comercial Aumenta Suas Vendas',
     'resumo': 'Entenda como fachada, permeabilidade visual, tipos de layout, iluminação e organização do caixa transformam lojas e restaurantes em espaços que vendem.',
     'data': '2025-11-28', 'data_fmt': '28 de novembro de 2025', 'leitura': '5 min', 'img': 'serve-bem-salao', 'cat': 'Arquitetura comercial',
     'autor': 'Rhomulo Maia · Base Jr.', 'og': 'projeto-comercial',
     'cta_titulo': 'Quer renovar a fachada ou o layout do seu ponto comercial?',
     'cta_texto': 'Projetamos lojas, restaurantes, cafeterias, consultórios e escritórios alinhados à identidade da sua marca e à operação.',
     'cta_href': 'projeto-comercial.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Em um mercado competitivo, o desenho da sua loja, cafeteria ou escritório vai muito além da estética. O layout — a forma como circulação, produtos, atendimento e iluminação se organizam — orienta o olhar do cliente e influencia diretamente a permanência e as vendas.</p>
<h2>1. Permeabilidade visual e jornada de entrada</h2>
<p>O primeiro passo é convidar quem passa na rua a entrar e se sentir à vontade para explorar o espaço:</p>
<ul>
  <li><strong>Fachada e vitrine:</strong> quando o interior fica escondido ou a entrada parece confusa, o cliente passa direto. Uma fachada aberta, bem iluminada e com identidade clara cumpre o papel de primeiro convite.</li>
  <li><strong>Zona de descompressão e ponto focal:</strong> nos primeiros passos após a entrada, o visitante ajusta o olhar ao ambiente; evitar excesso de obstáculos logo na porta e criar um ponto focal atraente mais à frente organiza o fluxo.</li>
  <li><strong>Tendência natural de circulação:</strong> observar o trajeto natural de entrada ajuda a posicionar lançamentos e itens de maior destaque onde o olhar do cliente realmente passa.</li>
</ul>
<h2>2. Modelos de layout conforme a estratégia do negócio</h2>
<ul>
  <li><strong>Layout em grade:</strong> corredores organizados e paralelos (comum em mercados e farmácias), pensado para facilitar busca rápida e expor grande variedade de itens.</li>
  <li><strong>Layout em circuito (loop):</strong> percurso guiado que conduz o cliente por quase todo o mix de produtos antes do caixa.</li>
  <li><strong>Layout livre:</strong> ilhas, nichos e bancadas com maior flexibilidade (muito usado em boutiques, cafeterias e showrooms), estimulando descoberta e experiência de marca.</li>
</ul>
<h2>3. Tempo de permanência e conforto sensorial</h2>
<p>Quanto mais confortável o cliente se sente, mais tempo permanece no local — o que tende a elevar o interesse pelos produtos ou serviços:</p>
<ul>
  <li><strong>Iluminação em camadas:</strong> iluminação técnica direcional destaca produtos e vitrines, enquanto luz geral acolhedora evita pressa.</li>
  <li><strong>Zonas de apoio:</strong> pequenos pontos de espera ou descanso evitam abandono por desconforto, especialmente em lojas com atendimento consultivo ou clínicas.</li>
  <li><strong>Conforto acústico e materiais:</strong> revestimentos bem escolhidos reforçam a identidade visual da marca e tornam o ambiente agradável para clientes e equipe.</li>
</ul>
<h2>4. Organização do ponto de venda (PDV)</h2>
<p>O local de pagamento encerra a experiência. Garantir espaço organizado para fila (sem bloquear corredores) e posicionar expositores discretos de itens complementares torna o fechamento fluido e produtivo.</p>
<p>Veja exemplos reais no nosso <a href="../portfolio.html">portfólio comercial</a> ou conheça como funciona o <a href="../projeto-comercial.html">projeto de arquitetura comercial em Santa Maria</a>.</p>'''},
    {'slug': 'iluminacao-e-ventilacao-natural-sao-essenciais-em-qualquer-projeto',
     'titulo': 'Iluminação e ventilação natural: por que são essenciais em qualquer projeto',
     'seo_title': 'Iluminação e Ventilação Natural em Projetos',
     'resumo': 'Descubra como orientação solar, janelas bem posicionadas e ventilação cruzada melhoram a saúde, reduzem a conta de energia e valorizam seu imóvel.',
     'data': '2025-11-18', 'data_fmt': '18 de novembro de 2025', 'leitura': '4 min', 'img': 'cleonice-sala-1', 'cat': 'Arquitetura',
     'autor': 'Rhomulo Maia · Base Jr.', 'og': 'projeto-de-casa',
     'cta_titulo': 'Quer projetar uma casa mais confortável e econômica no dia a dia?',
     'cta_texto': 'Analisamos a orientação solar e a ventilação do seu terreno desde o estudo preliminar do projeto arquitetônico.',
     'cta_href': 'projeto-de-casa.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Decisões que parecem simples na planta — como a posição das janelas e a orientação solar dos ambientes — definem o conforto térmico, a saúde dos moradores e os custos de energia durante toda a vida útil do imóvel.</p>
<h2>1. Saúde e bem-estar dentro de casa</h2>
<ul>
  <li><strong>Ritmo biológico e foco:</strong> a exposição à luz natural ao longo do dia ajuda a regular o ciclo circadiano, favorecendo sono, disposição e menor fadiga visual.</li>
  <li><strong>Prevenção de umidade e mofo:</strong> insolação adequada e circulação de ar são defesas naturais contra bolor, ácaros e odores de ambiente fechado — reduzindo inclusive riscos de <a href="../blog/patologias-da-construcao-como-identificar-e-tratar-infiltracoes-e-fissuras-antes-que-virem-problemas-graves.html">patologias ligadas à umidade</a>.</li>
  <li><strong>Renovação constante do ar:</strong> aberturas bem posicionadas diluem poluentes internos e mantêm os cômodos mais agradáveis.</li>
</ul>
<h2>2. Economia mensal e valorização patrimonial</h2>
<ul>
  <li><strong>Menor uso de iluminação artificial:</strong> ambientes bem iluminados durante o dia reduzem diretamente o consumo elétrico.</li>
  <li><strong>Conforto térmico passivo:</strong> estudar a posição do sol no verão e no inverno — fator especialmente importante no clima de Santa Maria — diminui a dependência contínua de ar-condicionado e aquecedores.</li>
  <li><strong>Valorização na revenda ou locação:</strong> imóveis claros, arejados e termicamente confortáveis têm maior procura e melhor liquidez no mercado.</li>
</ul>
<h2>3. Soluções técnicas que entram na planta</h2>
<ul>
  <li><strong>Ventilação cruzada:</strong> posicionamento de aberturas em fachadas opostas ou adjacentes para permitir entrada e saída contínua do ar sem comprometer privacidade ou estrutura.</li>
  <li><strong>Valorização estética dos espaços:</strong> a luz natural destaca texturas, cores e proporções, ampliando a sensação de espaço — recurso decisivo tanto em casas novas quanto em <a href="../blog/aproveitamento-de-espacos-solucoes-inteligentes-para-apartamentos-compactos-e-estudios.html">apartamentos compactos</a>.</li>
</ul>
<p>No <a href="../projeto-de-casa.html">projeto arquitetônico</a> e nas <a href="../reforma-e-interiores.html">reformas e interiores</a>, pensar luz e ventilação desde a primeira planta entrega economia real por décadas.</p>'''},
    {'slug': 'diferenca-do-projeto-arquitetonico-e-estrutural-e-por-que-voce-precisa-deles',
     'titulo': 'Diferença entre projeto arquitetônico e estrutural (e por que você precisa dos dois)',
     'seo_title': 'Projeto Arquitetônico e Estrutural: Diferenças',
     'resumo': 'Entenda o papel do projeto arquitetônico e do projeto estrutural, quem assina cada um e por que a integração entre arquitetura e engenharia evita erros.',
     'data': '2025-11-11', 'data_fmt': '11 de novembro de 2025', 'leitura': '4 min', 'img': 'fabricia-sala-1', 'cat': 'Construção',
     'autor': 'Rhomulo Maia · Base Jr.', 'og': 'projeto-de-casa',
     'cta_titulo': 'Vai construir e precisa começar pelo projeto certo?',
     'cta_texto': 'Orientamos o projeto arquitetônico e os complementares necessários para a sua obra com segurança técnica e orçamento realista.',
     'cta_href': 'projeto-de-casa.html#orcamento',
     'corpo_html': '''<p class="page-hero__lead" style="margin-bottom:1.4em">Ao planejar uma construção ou ampliação, é comum confundir o papel do projeto arquitetônico com o do projeto estrutural. Na prática, eles são complementares e indispensáveis: um define como a casa será vivida; o outro garante que ela se sustente com segurança e economia.</p>
<h2>Projeto arquitetônico: função, conforto e aprovação legal</h2>
<p>O projeto arquitetônico traduz as necessidades da família ou do negócio em espaços funcionais, confortáveis e esteticamente coerentes:</p>
<ul>
  <li><strong>Layout e funcionalidade:</strong> define tamanho dos cômodos, setorização, fluxos de circulação e posicionamento de portas, janelas e mobiliário.</li>
  <li><strong>Fachada e conforto ambiental:</strong> estuda volumetria, materiais, iluminação natural e ventilação.</li>
  <li><strong>Projeto legal para Prefeitura:</strong> comprova atendimento ao Plano Diretor e ao Código de Obras (recuos, taxa de ocupação, altura) para emissão do alvará.</li>
</ul>
<p>Em síntese, o arquitetônico define <strong>o que será construído, como será usado e qual será sua aparência</strong>.</p>
<h2>Projeto estrutural: segurança e otimização de materiais</h2>
<p>O projeto estrutural é o dimensionamento técnico que garante a estabilidade da edificação sob seu próprio peso, ventos e sobrecargas de uso:</p>
<ul>
  <li><strong>Cálculo de sustentação:</strong> dimensiona fundações, pilares, vigas e lajes com base no solo e nas cargas previstas.</li>
  <li><strong>Especificação de materiais:</strong> define resistência do concreto, diâmetro e posicionamento exato das armaduras de aço.</li>
  <li><strong>Economia sem desperdício:</strong> evita tanto o subdimensionamento (risco de fissuras e falhas) quanto o superdimensionamento desnecessário que encarece a obra.</li>
</ul>
<p>Em síntese, o estrutural define <strong>como a edificação será sustentada com segurança e uso racional de materiais</strong>.</p>
<h2>Por que um não substitui o outro</h2>
<p>Construir apenas com a planta arquitetônica deixa o dimensionamento de pilares, vigas e fundações no improviso; construir apenas pensando na estrutura resulta em ambientes mal resolvidos e sem aprovação municipal. Quando os projetos trabalham integrados — junto aos <a href="../projeto-eletrico-e-hidrossanitario.html">projetos elétrico e hidrossanitário</a> e à <a href="../blog/a-importancia-da-compatibilizacao-de-projetos.html">compatibilização</a> —, você evita retrabalhos caros e protege seu investimento.</p>
<p>Comece entendendo o custo inicial na nossa <a href="../calculadora-custo-de-obra.html">estimativa CUB-RS</a> e conheça o escopo do <a href="../projeto-de-casa.html">projeto de casa em Santa Maria</a>.</p>'''},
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
    'projeto-comercial': {'resp': ['gabriel', 'resoluto'], 'rel': ['projeto-eletrico-e-hidrossanitario', 'regularizacao-de-imovel', 'reforma-e-interiores'], 'leia': 'como-o-layout-do-seu-espaco-pode-aumentar-suas-vendas'},
    'regularizacao-de-imovel': {'resp': ['resoluto', 'gabriel'], 'rel': ['projeto-de-casa', 'projeto-eletrico-e-hidrossanitario', 'reforma-e-interiores'], 'leia': 'seu-imovel-esta-regularizado-entenda-os-riscos-de-ignorar-essa-etapa-e-porque-regularizar'},
    'projeto-eletrico-e-hidrossanitario': {'resp': ['resoluto'], 'rel': ['projeto-de-casa', 'regularizacao-de-imovel', 'reforma-e-interiores'], 'leia': 'a-importancia-da-compatibilizacao-de-projetos'},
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
# Estrelas: a Base Jr. pediu cinco em todos os cards (22/12/2026).
# Lídia: nota da pesquisa de satisfação. Pedro, Eloês e Gabriel: nota 5 confirmada pela Base Jr. em 22/12/2026.
# Depoimento novo sem nota conferida: use 'estrelas_confirmar': True, e o build avisa até a confirmação.
for _k in ('pedro', 'eloes', 'gabriel'):
    DEPOIMENTOS[_k].update({'estrelas': 5})
DEPOIMENTOS['lidia'].update({'estrelas': 5, 'estrelas_fonte': 'Nota máxima na pesquisa de satisfação'})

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
   'galeria': [('casa-sandra-carlos-fachada', 'Residência Sandra e Carlos'), ('amabile-area-gourmet', 'Área gourmet Amabile'), ('cleonice-gourmet', 'Área gourmet Cleonice'), ('fabricia-sala-1', 'Apartamento Fabrícia')],
   'incluso': ['Briefing com a família, no CT/UFSM ou online', 'Análise do terreno e das regras da Prefeitura', 'Estudo preliminar: planta, setorização e volumetria',
               'Imagens 3D da fachada e dos ambientes principais', 'Projeto legal para aprovação, com RRT/ART', 'Orientação sobre os projetos complementares'],
   'dep': 'pedro'},
 'reforma-e-interiores': {
   'gal_titulo': 'Reformas e interiores da Base Jr',
   'sub': 'Layout, marcenaria, iluminação e materiais definidos antes da obra, para investir no que importa e evitar retrabalho.',
   'bullets': ['Imagens 3D e lista de materiais para orçar', 'Marcenaria e iluminação sob medida', 'Plano de reforma com ART/RRT para o condomínio'],
   'galeria': [('andreo-cozinha-1', 'Projeto Andreo — cozinha'), ('savio-quarto-1', 'Suíte Sávio'), ('fabricia-lareira', 'Apartamento Fabrícia'), ('lidia-sala-hq', 'Projeto Lídia — estar')],
   'incluso': ['Medição e levantamento do que existe hoje', 'Estudo de layout com opções de distribuição', 'Imagens 3D dos ambientes',
               'Detalhamento de marcenaria e iluminação', 'Paginação de pisos e lista de materiais', 'Plano de reforma com ART/RRT, quando o condomínio exige'],
   'dep': 'lidia'},
 'projeto-comercial': {
   'gal_titulo': 'Espaços comerciais da Base Jr',
   'sub': 'Fachada e interiores que atraem clientes e organizam a operação, no orçamento de quem está crescendo.',
   'bullets': ['Fachada e ambientes com a identidade da marca', 'Layout pensado para o cliente e para a equipe', 'Imagens 3D para decidir antes da obra'],
   'galeria': [('stars-reuniao', 'Stars ACLRD — escritório'), ('serve-bem-fachada', 'Lancheria Serve Bem'), ('eleusa-espera', 'Clínica Eleusa'), ('analu-mural', 'Analu Pães de Queijo')],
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
# Conferido na ficha pública em 22/12/2026: 5,0 com 10 avaliações, todas de 5 estrelas. Reconferir antes de cada publicação.
SITE['google'] = {'url': 'https://www.google.com/maps?cid=8642003895776006760', 'nota': '5,0', 'avaliacoes': 10}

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
PROJETOS.append({'id': 'lidia', 'titulo': 'Projeto Lídia — sala de estar e dormitório', 'cat': 'reforma', 'label': 'Interiores', 'vclass': '',
                 'imgs': ['lidia-sala-hq', 'lidia-estante', 'lidia-quarto-1', 'lidia-quarto-2'],
                 'alts': ['Sala de estar em azul-petróleo com sofá claro, estante baixa com livros e tapete geométrico — Projeto Lídia',
                          'Detalhe da estante suspensa em madeira e branco com livros na sala de estar — Projeto Lídia',
                          'Dormitório com parede terracota, poltrona azul e escrivaninha integrada — Projeto Lídia',
                          'Vista da cabeceira, guarda-roupa em madeira e área de estudos no dormitório — Projeto Lídia'],
                 'resumo': 'Interiores residenciais com personalidade: sala de estar em azul-petróleo com estante sob medida e dormitório em tons terracota.',
                 'tags': ['Interiores', 'Residencial', 'Marcenaria'], 'avaliacao': 'Nota máxima na pesquisa de satisfação desta entrega', 'depoimento': 'lidia'})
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
SITE['cnpj'] = None          # preencher após confirmação formal da diretoria
SITE['razao_social'] = None  # preencher após confirmação formal da diretoria
HOME_SERV[1]['titulo'] = 'Projeto de reforma e interiores'   # taste-skill copy-headings: o título nomeia o serviço
# v7: "Em quanto tempo vocês respondem?" sai da home: o prazo de 24h úteis já aparece no herói e no formulário (taste-skill: um fato, uma vez)
FAQ_HOME_V4[:] = [q for q in FAQ_HOME_V4 if not q['p'].startswith('Em quanto tempo')]

# v27: retrato de um integrante na faixa final da home (recortado, fundo transparente).
# Ex.: {'arquivo': 'projetos/integrante-base.webp', 'alt': 'Integrante da Base Jr ...', 'w': 300, 'h': 520}
RETRATO = {'arquivo': 'projetos/integrante-base.webp', 'alt': 'Integrante da Base Jr sorrindo, de braços cruzados, com a camiseta da empresa', 'w': 560, 'h': 798}

# v27h: perguntas frequentes curtas (home e Sobre). Só fatos já confirmados no site.
FAQ_HOME_V27 = [
    {'p': 'Quanto custa um projeto e como pedir orçamento?', 'r': '<p>O investimento varia conforme a área e o escopo. O orçamento é gratuito: nossa equipe retorna em até 24h úteis e envia a proposta por escrito com prazo, entregáveis e valor.</p>'},
    {'p': 'Quem desenvolve e quem assina os projetos?', 'r': '<p>Estudantes de Arquitetura e Urbanismo e Engenharia Civil da UFSM desenvolvem os projetos, com revisão e assinatura técnica (RRT/ART) de profissionais habilitados parceiros (CAU/CREA) quando o escopo exige.</p>'},
    {'p': 'Por que o investimento costuma ser mais acessível?', 'r': MISSAO_FAQ['r']},
    {'p': 'Vocês executam obras ou atendem fora de Santa Maria?', 'r': '<p>Atuamos exclusivamente com projetos (arquitetura, interiores, regularização e complementares) — não executamos obras. Atendemos Santa Maria e região central do RS, também com reuniões online.</p>'},
]
FAQ_SOBRE_V27 = [
    {'p': 'O que é uma empresa júnior?', 'r': '<p>É uma associação civil sem fins lucrativos formada por estudantes de graduação e vinculada a uma instituição de ensino superior (Lei nº 13.267/2016).</p>'},
    {'p': 'O que muda para o cliente ao contratar uma empresa júnior?', 'r': '<p>Você contrata uma associação regida pela Lei nº 13.267/2016, com proposta por escrito, acompanhamento próximo da equipe da UFSM, revisão e assinatura técnica (RRT/ART) quando exigido e investimento mais acessível porque 100% da receita retorna para a formação acadêmica.</p>'},
    {'p': 'Se o projeto é feito por estudantes, quem é o responsável técnico?', 'r': '<p>Profissionais habilitados parceiros (arquiteto/CAU e engenheiro/CREA) revisam os projetos e assinam a RRT ou ART sempre que o escopo exige.</p>'},
    {'p': 'Para onde vão os recursos dos projetos?', 'r': '<p>A Base Jr. não distribui resultados entre membros: os recursos mantêm a estrutura e são reinvestidos na formação dos estudantes da UFSM (Lei nº 13.267/2016).</p>'},
    {'p': 'A Base Jr. tem vínculo com a UFSM?', 'r': '<p>Sim. É vinculada aos cursos de Engenharia Civil e Arquitetura e Urbanismo da UFSM, com sede no Centro de Tecnologia (sala 229) e plano acadêmico institucional (Resolução nº 130/2023).</p>'},
    {'p': 'Como faço para entrar na Base Jr.?', 'r': '<p>Estudantes de Engenharia Civil ou Arquitetura e Urbanismo da UFSM acompanham os processos seletivos no <a href="https://www.instagram.com/oficialbasejr/" target="_blank" rel="noopener">Instagram @oficialbasejr</a>.</p>'},
]

# v27i: fotos das gestões no Sobre ("Uma equipe que muda todo ano"). Passam sozinhas para o lado.
# Para incluir uma gestão antiga: gere a imagem (480–1600 px) em assets/img/projetos/ e adicione um item.
# 'legenda' é opcional (ex.: 'Gestão 2023'); deixe vazio se não tiver certeza do ano.
GESTOES = [
    {'img': 'equipe-campus', 'alt': 'Equipe da Base Jr reunida entre os pinheiros do campus da UFSM, com a bandeira da empresa', 'legenda': ''},
    {'img': 'equipe-evento', 'alt': 'Membros da Base Jr em um palco, com a bandeira da empresa e um troféu', 'legenda': ''},
    {'img': 'equipe-escadaria', 'alt': 'Equipe da Base Jr de braços cruzados em uma escadaria do campus da UFSM, com a bandeira da empresa', 'legenda': ''},
]

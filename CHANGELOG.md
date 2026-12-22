# Changelog — Base Jr. (Digital Experience 2027)

Todas as mudanças notáveis da branch `redesign/digital-experience-2027` em relação à versão de referência (`main`), seguindo o Brandbook oficial da Base Jr., WCAG 2.2 AA e evidências documentadas em `docs/`.

---

## [Rodada 08] — 2026-12-22 — Serviços, galeria viva, portfólio em mosaico e blog editorial

- **Nossos serviços:** as frases "Projetamos o que vai ser construído." e "Regularizamos o que já existe." viram o título de cada card; texto em cima, foto ancorada na base. Projeto arquitetônico fica no degradê ciano e Regularização no cinza original (`--cinza`, `#F5F3F2` / `#1B252A`); o laranja sai. No celular, uma coluna.
- **Projetos da nossa equipe:** movimento contínuo de 28 px/s em laço, com setas e botão de pausa. Para com o mouse, o dedo ou o foco do teclado; começa parado com `prefers-reduced-motion`. A barra laranja virou um fio cinza que some nas pontas.
- **Quem nós somos:** "24h úteis" sai da faixa de números e entra "Reinvestimos os recursos dos projetos na formação técnica dos nossos estudantes", sem percentual. O prazo de 24h continua na FAQ, no contato e nos fechamentos.
- **Avaliações:** selo agregado do Google removido. Os quatro cards têm cinco estrelas amarelas. A nota de Lídia vem da pesquisa de satisfação; as de Pedro, Eloês e Gabriel foram confirmadas pela Base Jr. em 22/12/2026. Depoimento novo sem nota conferida usa `estrelas_confirmar` em `conteudo.py` e gera aviso no build.
- **Portfólio:** mosaico de 12 colunas com nome, categoria e resumo sobre a foto no hover e no foco; no toque, nome e categoria ficam sempre visíveis. A função `mosaico()` calcula a composição de cada filtro. Filtros, lista técnica, contador e ampliação preservados.
- **Blog:** o artigo com a data mais recente vira o destaque sozinho; os demais entram em grade que se ajusta à quantidade. Autor, `<time>` e capa tipográfica nova para os 4 guias sem foto. URLs e artigos iguais; entra `CollectionPage` com `ItemList`.
- **Eventos:** `cta_click` ganha os locais `home_projetos_carrossel`, `portfolio_mosaico`, `portfolio_lista`, `portfolio_lightbox`, `blog_destaque` e `blog_grade`.

---

## [Rodada 07] — 2026-12-22 — Registro de pedidos pronto para ligar

- **Formulário:** envia contato, serviço, estimativa CUB, página, origem da campanha, texto do aceite e um ID que evita duplicados. Só confirma quando o destino responde que registrou; limite de 20 s e volta para WhatsApp/e-mail em qualquer falha.
- **Receptor:** `gerador/integracoes/receptor-pedidos.gs` grava em planilha do Google e avisa por e-mail. Guia em `docs/registro-de-pedidos.md`.
- **`obrigado.html`:** diz "registrada" apenas quando houve envio confirmado na sessão; aberta direto, convida a entrar em contato.
- **Eventos:** `form_start` e `form_submit` passam a contar quem aceita os cookies no meio do caminho.
- **Privacidade:** o trecho sobre o registro aparece quando `SITE['form_endpoint']` é preenchido; prazo em `SITE['form_retencao']`.
- **Ainda desligado:** `form_endpoint` continua vazio.

---

## [Rodada 06] — 2026-12-22 — Correções no celular

- **Largura:** botões quebram linha abaixo de 640px, filhos de grid encolhem (`min-width: 0`) e tabelas (`.data-table`) ficam compactas. Corrige Contato, serviços, Transparência, Privacidade e o artigo do CUB.
- **Home no celular:** os 5 links de serviço voltam aos cards, com 44px de altura. Rodapé volta a mostrar serviços e links institucionais, com o contato primeiro.
- **Cabeçalho:** logo e "Pedir orçamento" aparecem desde o topo em Portfólio e Sobre; só a Home os esconde, porque a capa já traz os dois.
- **Capas:** macros `pic_capa` e `preload_capa` servem um recorte vertical (`*-capa-m.webp`, 34 a 86 KB) até 639px. Capa nova exige gerar esse arquivo.
- **Formulário:** telefone valida DDD, primeiro dígito e números repetidos; aceita número colado com +55.
- **Teclado e menus:** foco visível no comparador Antes/Depois, dropdown "Serviços" fecha ao sair com Tab, menu mobile fecha ao alargar a tela.

---

## [Rodada 05] — 2026-12-22 — Foto da equipe visível, galeria ampliada, avaliações com nota real e superfícies da paleta

- **`Quem nós somos`:** a foto saiu de baixo da camada laranja; ocupa a direita e funde só na folhagem da borda. Números em faixa própria, sem cards sobre as pessoas. No mobile a foto vem primeiro.
- **Galeria `.pf-car`:** largura total, 2 fileiras, 13 projetos (3 peças altas), rolagem lateral com barra visível, setas que avançam um trecho da tela; título sempre visível em telas de toque.
- **Avaliações:** selo do Google (`SITE['google']`: 5,0, 10 avaliações, conferido em 22/12/2026) com link; card ativo maior, em azul-marinho; macro `estrelas()` exibe nota só quando registrada (Lídia, CSAT 100). Sem Review Schema. Carrossel com 3 clones por lado para telas largas.
- **Cores:** `--tint` e `--card` deixam de ser azul claro e passam a Deep Orange diluído; no escuro, azul-marinho. Novos tokens `--gd-laranja`, `--gd-marinho` e `--gd-bandeira`.
- **Ferramentas:** 12 agentes em `.claude/agents` e diretrizes em `CLAUDE.md`.

---

## [Rodada 04] — 2026-12-22 — Nova Direção Visual (Faixas Coloridas da Marca, Serviços + Portfólio Unificados, Quem Nós Somos Full-Bleed & Avaliações Ciano Circulares)

- **Faixas alternadas de cor em todo o site (`assets/css/base27.css`):** eliminadas todas as faixas cinzas genéricas (`.s11--tint`) nas 47 páginas, substituídas por Ciano suave da marca (`#E6F4F7` claro / `#102530` escuro com bordas ciano) alternando com branco/grafite-marinho, com WCAG 2.2 AA verificado em todos os textos e links.
- **Serviços + Carrossel de Portfólio unificados (`home.html`, `base27.css`, `base27.js`):** cabeçalho à esquerda (`Nossos serviços` + `Projetamos... Regularizamos...`), 2 cards de serviço em cores contrastantes da marca (`.ar11--orange` `#CC4506` + `.ar11--cyan` `#0B4A5C`, preservando 2×2 quadrados no mobile), seguidos na mesma seção por carrossel horizontal `.pf-car` de 10 projetos reais com overlay de título/categoria exibido apenas no `:hover`/`:focus-visible` e link `Ver todos os projetos →` abaixo das imagens.
- **`Quem nós somos` full-bleed integrado (`home.html`, `base27.css`):** fotografia real `equipe-escadaria` full-bleed fundida em gradiente Deep Orange abrigando os 4 blocos de números (`.quem27__nums`, 2×2 no mobile) movidos do topo da Home; removida a faixa de `Parceiros técnicos e institucionais` de `home.html` e `sobre.html` (preservando `inst5` no rodapé).
- **Avaliações em carrossel circular MANUAL com destaque Ciano (`partials/ui.html`, `base27.css`, `base27.js`):** removido auto-scroll e botão `Pausar rolagem`; implementado loop circular infinito manual (setas, clique nos vizinhos, pontos, teclado e gesto touch, sempre com vizinhos visíveis à esquerda/direita) com card central destacado em Ciano da marca (`#00738A` claro 5,50:1 AA / `#0A5E73` escuro 7,35:1 AAA) e zero estrelas falsas.
- **Polimentos preservados de #41:** suavização mobile da base do Arthur Goulart (`mask-image: linear-gradient(#000 82%, transparent)` em `<=959px`), alinhamento de metadados dos 12 cards do blog e `height="798"` sincronizado.

---

## [Rodada 03] — 2026-12-21 — Feedback Direto do Usuário (10 Ajustes: Carrossel Infinito, Arthur Goulart, Parceiros, MEJ, 12 Posts & Geometria 2/4/6/8px)

### Implementado & Padronizado (UX / UI / Ativos / Conteúdo / SEO)
- **Carrossel contínuo infinito acessível de Avaliações (`assets/css/base27.css`, `assets/js/base27.js`, `partials/ui.html`):** loop horizontal contínuo via GPU (`40s` desktop / `32s` mobile) dos 4 relatos reais sem salto (`padding-right: 16px` + `translateX(-50%)`), clones marcados com `aria-hidden="true"` e `tabindex="-1"`, pausa tripla obrigatória (`:hover` desktop, `:focus-within` e botão acessível `Pausar rolagem`/`Continuar rolagem`, WCAG 2.2.2) e fallback estático sob `prefers-reduced-motion`. Zero depoimentos ou estrelas inventadas.
- **Recorte e limpeza de bordas do Arthur Goulart (`assets/img/projetos/integrante-base.webp` + demais recortes):** aplicada descontaminação de halo alpha (eliminando bordas claras sobre `#122942`) e re-enquadramento logo abaixo dos braços cruzados (`560×798`), preservando os originais em backup e equilibrando a presença visual na faixa `eq27`.
- **Padronização óptica dos 6 logos de Parceiros (`assets/img/logos/*.webp`, `assets/css/base27.css`, `partials/ui.html`):** removidos fundos cinza/preto e margens ociosas via Pillow (`prasino` convertido para traço grafite limpo, `resoluto` sem caixa preta com respiro inferior, `falk-tintas` e `ufsm` limpos, `gabriel-munhoz` cropado e `inovatec-ufsm` em selo circular) dentro de grade uniforme (`6 col` desktop / `3×2` mobile) com `object-fit: contain` em placas padronizadas no claro e no escuro.
- **Geometria arquitetônica mais quadrada (`assets/css/base27.css`, `docs/DESIGN_SYSTEM.md`):** refinada a escala fechada para `--r-xs: 2px`, `--r-sm: 4px`, `--r-md: 6px`, `--r-lg: 8px` (`.ar11` com nested radius `8 - 6 = 2px`; proporções `16/10` no blog/portfólio e `4/3` em `.gestoes-grid`).
- **Menu e Home mais limpos (`base.html`, `home.html`, `partials/ui.html`, `portfolio.html`, `projeto.html`, `post.html`):** link `Início` exibido como 1º item em todas as páginas internas (`page.og != 'home'`) e omitido na Home; removidos CTAs secundários `Quanto custa construir?` (Hero) e `Preencher briefing` (`eq27`) da Home; removidas todas as 9 tags/pills sobre fotos no Portfólio, Projeto, Home e Blog (mantendo apenas `.bat__tag` funcional no comparador Antes/Depois).
- **Reformulação de `Sobre Nós` — MEJ & Valores (`sobre.html`, `conteudo.py`):** nova seção `#mej` (Lei nº 13.267/2016, Brasil Júnior & FEJERS, UFSM & impacto em Santa Maria), subbloco `.mej-values` com 4 Valores na Prática no painel Brandbook e nova pergunta no FAQ.
- **Migração de 10 posts reais do blog (`gerador/conteudo.py`, `gerador/build.py`, `blog.html`, `post.html`, `docs/blog-migration-batch1.md`, `docs/SEO_AUDIT.md`):** acervo ampliado de 2 → **12 posts reais** (build expandido de 37 → **47 páginas**, `sitemap.xml` com 44 URLs indexáveis), grade `4×3` desktop, capas tipográficas limpas `.article-card__img--typo` para os 4 temas sem foto 3D, `BlogPosting` com autor nominal real e `sv.leia` conectado nas 5 LPs.
- **Refinos da Onda 4 (Ciclo 1 — #41/#42):** mantido `.btn` em `4px` (affordance aprovada no teste visual); equilibrados os 6 parceiros com placas `72px` (`60px` mobile, `#ECE9E5` no escuro) e compensação óptica individual (`56/48/40/30px` desktop, `46/40/34/26px` mobile); suavizada a base do recorte do Arthur no mobile (`<=959px`) com `mask-image: linear-gradient(#000 82%, transparent)`; alinhados metadados dos 12 cards do blog (categoria em linha 1, data + leitura em linha 2); sincronizado `height="798"` no HTML de `integrante-base.webp`.

---

## [Rodada 02] — 2026-12-21 — Sistema Unificado, Geometria, Rodapé Ciano, Avaliações & SEO

### Pesquisa & Estratégia Documentadas
- Criado `docs/DESIGN_INTELLIGENCE.md` com síntese de fontes primárias (W3C/WCAG, NN/g, Baymard, Stanford Web Credibility, Google Search Central, web.dev e literatura revisada por pares sobre curvatura/forma).
- Criado `docs/SEO_AUDIT.md` cobrindo auditoria técnica, on-page, local e Schema.org nas 37 páginas.
- Atualizado `docs/conversion-and-ads-strategy.md` com Hipóteses Mensuráveis de Experimentação (`H1–H6`), explicitando dependência de dados reais de campo.
- Criado `docs/DESIGN_SYSTEM.md` consolidando tokens, contrastes, geometria, componentes e estados.

### Padronizado & Implementado (UI / Design System / Frontend)
- **Geometria moderadamente quadrada (`assets/css/base27.css`):** consolidados todos os raios de borda numa escala fechada de 4 tokens (`--r-xs: 4px`, `--r-sm: 8px`, `--r-md: 12px`, `--r-lg: 16px`), removendo botões cápsula (`980px`) e cantos excessivamente arredondados (`24–36px`), com nested radius exato (`16px - 8px = 8px`) nos cartões de serviço `.ar11`.
- **CTAs primários 100% em Laranja AA (`assets/css/base27.css`, templates):** `.btn--cta` e `.btn--orange` unificados sob `--bj-orange-btn: #C84305` com texto `#FFFFFF` (4,93:1 AA), hover `#B03903` (6,12:1), active `#9A3102` + `scale(0.97)` (7,46:1), foco de alto contraste, estados `disabled` e `.is-loading`. Removido amarelo `#FFD000` de botões CTA; verde `.btn--wa` restrito à confirmação/handoff pós-formulário.
- **Fechamento humano `.eq27` em Azul-Marinho (`#122942`):** substitui painel laranja anterior para destacar o CTA primário laranja (3,00:1 figura-fundo SC 1.4.11) e criar transição harmônica ao rodapé ciano.
- **Rodapé institucional com Ciano marcante (`assets/css/base27.css`, `base.html`):** filete superior `5px solid #00A5C5`, fundo `linear-gradient(180deg, #0B4A5C 0%, #122942 100%)` (contraste AAA ≥9,78:1 para branco/logos `inst5` e 6,83:1 para ícones `#7CE7FA`), marca geométrica discreta `.footer__mark` (`opacity: 0.055`) fora da área de texto, preservando a faixa institucional `inst5`.
- **Carrossel horizontal de Avaliações W3C APG (`assets/css/base27.css`, `assets/js/base27.js`, `home.html`, `partials/ui.html`):** cabeçalho centralizado com subtítulo factual (`4 relatos reais`), trilho horizontal com card ativo centralizado (`border-top: 3px solid #FFD000`) e vizinhos parcialmente visíveis clicáveis (desktop/mobile via `::before`/`::after` + `scroll-snap`), setas, pontos clicáveis, navegação por teclado (`ArrowLeft`/`ArrowRight`/`Home`/`End`), `aria-live="polite"`, sem autoplay e sem estrelas falsas; corrigido reset de lista via `:where(ul[role="list"], ol[role="list"])` (especificidade `0,0,0`), alinhamento avatar+nome no mobile (`flex: 1 1 140px; min-width: 0`) e fallback sólido `background-color` no `.footer` para auditores WCAG automatizados.
- **Animações suaves e seguras:** adicionada revelação progressiva sutil abaixo da dobra (`opacity` + `translateY(10px)`, `360ms`) via `IntersectionObserver`, sem bloquear 1ª dobra/LCP, sem esconder conteúdo sem JS e desativada sob `prefers-reduced-motion`.
- **Acessibilidade & Polimento Mobile (`docs/SKILLS_PLAYBOOK_PTBR.md`):** vinculados erros de formulário via `aria-describedby` + `inputmode="tel"`/`"numeric"` (`partials/ui.html`, `calculadora.html`); campos em `font-size: max(1rem, var(--fs-body))` (previne auto-zoom iOS) e `.field select option` para Windows Dark Mode; `touch-action: manipulation`, `overscroll-behavior: contain` em `.mnav__body`/`.g27__lb`, `scroll-margin-top`/`bottom` em `[id]`, `env(safe-area-inset-bottom)` no `.mnav__body`/`.consent-banner`/`.g27__lb` e retorno de foco (`lastOpener.focus()`) no fechamento do lightbox `<dialog>`.

### Corrigido & Padronizado (SEO Técnico, On-Page & Dados Estruturados)
- **Corrigido truncamento mid-word em 18 páginas de projetos (`gerador/build.py`):** implementado `trunc_words(texto, limite)` garantindo `<title>` (`<= 60` chars com `| Base Jr.` íntegro) e `<meta name="description">` (`<= 155` chars sem palavras cortadas).
- **Schema.org padronizado (`gerador/build.py`):** adicionado `WebSite` na Home; atualizado `ORG` para `["Organization", "LocalBusiness"]` com `areaServed` real (`Santa Maria` + `Região Central do RS`) e `contactPoint`; embutido `ORG_MIN` em `Service.provider`, `CreativeWork.creator` e `BlogPosting.publisher`/`author` (eliminando 25 referências `@id` soltas); completado `BlogPosting` (`description`, `dateModified`, `inLanguage`); adicionado `BreadcrumbList` em `politica-de-privacidade.html`; mantidas **0** ocorrências de `Review`/`AggregateRating` autorreferente.
- **SEO On-Page & Arquitetura Interna (`base.html`, `lp.html`, `calculadora.html`, `conteudo.py`, `build.py`):** promovidos `<h3 class="footer__h">` para `<h2 class="footer__h">` (eliminando salto `h1 → h3` em `obrigado.html` e `404.html`); omitido `og:url` em `404.html` mantendo `rel="canonical"` para `audit.py`; renderizado `sv.leia` nas LPs e link contextual do guia CUB-RS na calculadora; ajustados títulos `<= 60` chars e descriptions `<= 155` chars; atribuído `og:image` por serviço nos 18 projetos; corrigido `robots.txt` para modo `PRODUCAO=1` (mantendo `PRODUCAO=False` fechado na prévia).

---

## [Rodada 01] — 2026-12-21 — Simplificação da Home, Brandbook AA, LGPD & Conversão

### Simplificado & Removido
- Home reduzida de **711 para 359 palavras** visíveis no `<main>`, removendo eyebrows `.eb11` redundantes, `.tools-row` duplicado, 4 badges repetidos sobre o mosaico (substituídos por 1 legenda `.pj11__nota`), `.h27__linha` degradê arco-íris, grade blueprint `.reg-plate` no card de serviço (substituída pela renderização real `stars-planta3d`), SVGs atrás de texto e 2 perguntas excessivas do FAQ.
- Seção `#proposito` condensada em faixa editorial neutra `.ess27` (detalhes de Missão/Visão preservados em `sobre.html`).
- Removido `<link>` externo do Google Fonts (100% Montserrat local `400/600/700`, eliminando erro de rede no console).
- Removidos parallax `--h27p` e animação lenta `data-count` que exibia números intermediários incorretos no scroll.

### Corrigido & Implementado
- **Acessibilidade e Contraste WCAG 2.2 AA:** corrigidas todas as falhas de contraste no modo claro e escuro, reestruturado `.consent-banner` fora do `<footer>` (`z-index: 120`), corrigido posicionamento mobile do header transparente (`hdr27-sobre`), enquadramento de `stars-planta3d` e concordância nas LPs.
- **Growth / LGPD (`assets/js/base27.js`, `gerador/build.py`, `docs/conversion-and-ads-strategy.md`):** implementado Basic Consent Mode v2 estrito (0 tags/eventos antes do aceite, revogação com limpeza de cookies), captura/persistência de UTMs em `sessionStorage`, continuidade Calculadora CUB-RS → Contato, pré-seleção `?servico=`, copy honesta no handoff sem jargão de prévia, correção de `#orcamento` duplicado nas LPs e 7 eventos deduplicados sem PII no `dataLayer`.

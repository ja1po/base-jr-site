# Base Jr. — Redesign Digital Experience 2027

Site institucional e de captação da **Base Jr.** — Empresa Júnior de **Engenharia Civil e Arquitetura e Urbanismo da UFSM** (Centro de Tecnologia, sala 229 · Santa Maria – RS).

Este `README.md` consolida a **situação atual do site**, a **direção editorial e visual aprovada**, o **histórico das Rodadas 01 a 05**, a **arquitetura e operação de build**, o **backlog priorizado pré e pós-publicação** e as **skills de design/engenharia aplicadas**.

---

## 1. Situação Atual do Site

| Dimensão | Estado Atual Verificado (22/12/2026) |
| :--- | :--- |
| **Branch ativa** | `redesign/digital-experience-2027` *(branch `main` preservada intacta como referência publicada em `ja1po.github.io/base-jr-site/`)* |
| **Ambiente de build** | `PRODUCAO=False` (`<meta name="robots" content="noindex, nofollow">` e `robots.txt` fechado — prévia local segura em `http://localhost:8765/`) |
| **Páginas geradas** | **47 páginas HTML estáticas** (`sitemap.xml` com **44 URLs** prontas para produção + utilitárias `noindex`: `obrigado.html`, `design-system.html`, `404.html`) |
| **Conteúdo real no ar** | **18 projetos reais** (com comparador Antes/Depois em `sibrama.html` e `quarto.html`), **5 landing pages de serviço**, **12 artigos reais no Blog** (2 guias locais + 10 artigos migrados do WordPress atual `basejr.com.br`), **Calculadora CUB-RS**, **Checklist antes de construir**, **Sobre Nós** (MEJ & Valores), **Transparência** e **Política de Privacidade (LGPD)** |
| **Qualidade & QA ao vivo** | Auditoria de 22/12/2026 nas 47 páginas: 0 erros de console, 0 imagens quebradas, contraste AA sobre fundos sólidos. Os problemas de celular encontrados nela foram corrigidos na Rodada 06. Falta testar em aparelho real, Safari e Firefox. Detalhes em [`docs/auditoria-2026-12-22.md`](docs/auditoria-2026-12-22.md) |
| **Métricas locais (laboratório)** | Altura da Home reduzida em **21%** vs. Rodada 02 (`6.054 px` → `4.779 px` desktop; `4.706 px` mobile) · `CLS 0,0000–0,0146` · `LCP` local `176–712 ms` *(sem throttling; validação remota 4G e CrUX de campo aguardam staging/produção HTTPS)* |

---

## 2. Direção do Projeto e Decisões Aprovadas

Todo o redesign é guiado pelo **Manual de Marca oficial da Base Jr.** e pelas diretrizes diretas de produto e usabilidade:

### Identidade Visual & Acessibilidade (WCAG 2.2 AA)
- **Tipografia:** **100% Montserrat local** (`assets/fonts/` nos pesos `400`, `600` e `700`, `55,1 KB` no total, pré-carregadas com `font-display: swap`; zero dependência de Google Fonts).
- **Paleta oficial com hierarquia funcional:**
  - **Deep Orange `#DD4C07`** — assinatura da marca; **100% dos CTAs primários** unificados em `#C84305` com texto branco (**4,93:1 AA**); blocos institucionais em `#CC4506` (`#B83D04` no escuro).
  - **Branco `#FFFFFF`** — base principal de leitura e respiro (alternando no escuro com `#111518`).
  - **Turquoise Blue `#00A5C5`** — filetes, foco e links (`#006A80` AA) e degradê com o azul-marinho (`#122942 → #0B4A5C`, `--gd-marinho`) no card de Regularização, no card ativo de avaliações, no fechamento `.eq27` e no rodapé. **Não é usado como fundo azul claro.**
  - **Faixas alternadas (`.s11--tint`)** — degradê do branco até o Deep Orange diluído (`#FCEFE8`, 9%); no escuro, azul-marinho `#11202F`.
  - **Degradê da bandeira (`--gd-bandeira`)** — ciano, marinho, laranja e amarelo, como na bandeira da equipe; restrito ao filete do rodapé e do card ativo de avaliações.
  - **Tangerine Yellow `#FFD000`** — restrito a destaques pontuais (filete do card de avaliações e resultado da calculadora CUB-RS sobre azul-marinho); **nunca em botões CTA**.
  - **Azul-Marinho `#122942`** — fechamento humano (`.eq27`), base do rodapé, calculadora e painel técnico de etapas.
  - **Verde `#00875A`** — uso estritamente semântico em confirmação/handoff pós-formulário (`4,55:1 AA`).
- **Geometria arquitetônica mais quadrada:** escala fechada de 4 tokens (`--r-xs: 2px`, `--r-sm: 4px`, `--r-md: 6px`, `--r-lg: 8px`, com *nested radius* exato `8 − 6 = 2px` em `.ar11` e botões validados em `4px` com affordance de clique preservada; `50%` restrito a avatares, toggle de tema e alça do slider).

### Experiência, Home Enxuta e Arquitetura das Páginas
- **Home direta (*"bater o olho e entender tudo"*):** 1 CTA primário limpo na Hero (*Pedir orçamento*) e 1 CTA primário no fechamento humano `.eq27` (*Falar com a equipe*, com recorte do integrante tratado sem halo em `560×798` e máscara suave no mobile).
- **Serviços + galeria de projetos (`#servicos`):** 2 blocos contrastantes (laranja para Projeto Arquitetônico, marinho para Regularização e Engenharia), seguidos por uma **galeria horizontal em largura total, com 2 fileiras e 13 projetos** (3 peças altas ocupam as duas). Fotos limpas em repouso; título no hover/foco e sempre visível em telas de toque.
- **`Quem nós somos` + 4 números:** foto da equipe (`equipe-escadaria`) à direita, sem camada de cor sobre as pessoas; a fusão com o laranja acontece só na folhagem da borda. Os 4 indicadores ficam em uma faixa abaixo da foto (`2×2` no mobile).
- **Avaliações (`#depoimentos`):** carrossel manual em largura total, com card ativo maior em azul-marinho e cinco estrelas em todos os cards, a pedido da Base Jr. A nota de Lídia vem da pesquisa de satisfação; as de Pedro, Eloês e Gabriel foram confirmadas pela Base Jr. em 22/12/2026. Depoimento novo sem nota conferida recebe `estrelas_confirmar` e gera aviso no build.
- **Navegação contextual e páginas limpas:** link `Início` exibido como 1º item do menu (desktop e mobile) **somente nas 46 páginas internas** (mantendo o topo da Home limpo); **zero tags/pills sobre fotos** no Portfólio, Projeto, Home e Blog (mantidos apenas os rótulos funcionais *Antes / Depois* no slider interativo); faixa `Parceiros técnicos e institucionais` removida da Home e de `Sobre Nós`, preservando intacta a faixa institucional `inst5` no rodapé.
- **`Sobre Nós` aprofundado em MEJ e Valores:** seção dedicada ao Movimento Empresa Júnior (`#mej`: Lei Federal nº 13.267/2016, Brasil Júnior, FEJERS, Resolução UFSM nº 130/2023 e impacto local em Santa Maria), Propósito/Missão/Visão fiéis ao Brandbook + **4 Valores na Prática**.

### Regras Inegociáveis do Projeto
- **ZERO** imagens externas, banco de imagens ou geradas por IA — apenas ativos locais verificados em `assets/img/` ou capas tipográficas limpas.
- **ZERO** `[PLACEHOLDER]` em qualquer página gerada.
- **ZERO** depoimentos ou métricas institucionais inventadas; estrelas sem nota registrada exigem confirmação antes de publicar (`SITE['cnpj']`, `SITE['razao_social']` e `SITE['atendimento']` permanecem omitidos até confirmação formal da Diretoria; `SITE['google']` deve ser reconferido na ficha pública antes de cada publicação).
- **ZERO** `Review` / `AggregateRating` Schema autorreferente (conformidade com o Google Search Central).
- **LGPD estrita (Basic Consent Mode v2):** zero tags/eventos de rastreamento antes do aceite explícito, revogação imediata com limpeza de cookies e **zero PII** no `dataLayer`.

---

## 3. Evolução Realizada (Rodadas 01 a 05)

| Rodada | Entregas Principais Consolidadas |
| :--- | :--- |
| **Rodada 01** | Simplificação estrutural da Home (redução de texto redundante, remoção de grades/SVGs ruidosos e eyebrows duplicados), migração para **100% Montserrat local**, correção global de contraste WCAG 2.2 AA (claro/escuro), Basic Consent Mode v2 estrito, persistência de UTMs, continuidade Calculadora CUB-RS → Contato e pré-seleção `?servico=`. |
| **Rodada 02** | Criação da documentação-base (`DESIGN_INTELLIGENCE.md`, `DESIGN_SYSTEM.md`, `SEO_AUDIT.md`, `SKILLS_PLAYBOOK_PTBR.md`), unificação de **100% dos CTAs primários em Laranja AA (`#C84305`)**, fechamento `.eq27` em Azul-Marinho (`#122942`), rodapé institucional Ciano-Navy (`#00A5C5` + `#0B4A5C → #122942` + `inst5`), correção de truncamento mid-word em `<title>`/`<meta description>` nas 18 páginas de projetos, Schema.org limpo sem `@id` soltos, revelação suave abaixo da dobra e polimentos mobile/A11y (iOS anti-zoom, `aria-describedby`, foco em `<dialog>`, `safe-area-inset`). |
| **Rodada 03** | **Geometria mais quadrada (`2/4/6/8px`, `.btn` validado em `4px`)**, link `Início` condicional nas 46 páginas internas, 1 CTA primário por dobra na Home, remoção de todas as 9 tags `.tg11`/`.h27__tag` sobre fotos, descontaminação alpha (-91% de halo) + re-enquadramento `560×798` + `mask-image` mobile do Arthur Goulart (`integrante-base.webp`), reformulação completa de `sobre.html` (MEJ, Lei nº 13.267/2016, Brasil Júnior, FEJERS, UFSM e 4 Valores na Prática) e **migração de 10 artigos reais do blog atual** (`basejr.com.br` → **12 posts reais**, 4 capas tipográficas limpas, `BlogPosting` válido, build expandido para **47 páginas**). |
| **Rodada 04** | Substituição de todas as faixas cinzas por **faixas coloridas da marca** (`.s11--tint` em Ciano Suave em todas as 47 páginas + blocos Deep Orange e Navy sem fresta antes do `.eq27`), remoção de `Parceiros técnicos e institucionais` na Home e em `Sobre Nós`, bloco unificado **`Nossos serviços`** (cards Laranja + Ciano) + **carrossel horizontal de 10 projetos** com overlay apenas no hover/focus, **`Quem nós somos` full-bleed** com foto em gradiente e 4 números integrados, **carrossel circular manual infinito de avaliações** com card central em Ciano AA (desktop e mobile) e validação final de 38 vistas sem erros. |
| **Rodada 05** | Fim das faixas azul claro (superfícies derivadas do Deep Orange e degradês da marca), foto da equipe sem camada por cima, galeria de projetos em 2 fileiras e largura total, card ativo de avaliações ampliado, selo 5,0 do Google e auditoria das cinco frentes. |
| **Rodada 06** | Correções no celular: largura das páginas, serviços e rodapé de volta à home, logo e orçamento em Portfólio e Sobre, capas nítidas, validação de telefone, foco do comparador e menus. |
| **Rodada 07** | Registro de pedidos pronto para ligar: envio completo do formulário, receptor para planilha do Google, página de obrigado condicionada e guia de ativação. |
| **Rodada 08** | Cards de serviço com as frases como título e cinza de volta, carrossel de projetos em movimento contínuo com pausa, "Reinvestimos" no lugar das 24h, cinco estrelas em todos os depoimentos, portfólio em mosaico e blog editorial com destaque automático. |

---

## 4. Como o Site Está Sendo Construído e Operado

### Arquitetura Técnica
O site é **100% estático** (zero banco de dados, zero framework JS pesado, zero dependências externas em runtime):

```text
gerador/
├── build.py              # Compilador estático (Jinja2 → 47 HTMLs + sitemap.xml + robots.txt)
├── conteudo.py           # Fonte única de dados (serviços, 18 projetos, 12 posts, CUB-RS, FAQs, depoimentos)
├── img_meta.json         # Metadados de larguras/proporções dos WebPs responsivos locais
├── symbol_inline.svg     # Símbolo geométrico oficial inline da Base Jr.
└── templates_2027/       # Templates Jinja2 canônicos (base.html, partials/ui.html, paginas/*.html)

assets/
├── css/base27.css        # Design System completo claro/escuro (80,8 KB; ~16 KB gzip)
├── js/base27.js          # Vanilla JS defer: LGPD/UTM, carrosséis, lightbox, slider, calculadora, form (41,3 KB)
├── fonts/                # Montserrat local woff2 (400, 600, 700 — 55,1 KB total)
└── img/                  # Projetos WebP responsivos, OG images (1200×630), logos locais e institucionais

index.html, sobre.html, portfolio.html, blog.html, contato.html, ...  # Saída estática gerada
projetos/*.html           # 18 páginas individuais de projetos
blog/*.html               # 12 artigos individuais do blog
```

### Comandos de Build e Prévia Local
**Pré-requisitos:** Python `3.12+` com `jinja2` instalado (e Node.js opcional para checagem de sintaxe JS).

```powershell
# 1. Gerar todas as 47 páginas em modo de prévia segura (PRODUCAO=False -> noindex, nofollow)
python gerador/build.py .

# 2. Subir servidor local de prévia (http://localhost:8765/)
python -m http.server 8765

# 3. Validar sintaxe do JavaScript (opcional)
node --check assets/js/base27.js
```

**Geração para produção** *(executar somente após concluir os bloqueadores P0 da Seção 5)*:

```powershell
# Windows PowerShell
$env:PRODUCAO="1"; python gerador/build.py .
```

```bash
# Linux / macOS / Git Bash
PRODUCAO=1 python gerador/build.py .
```

### Mapa da Documentação (`docs/` + `CHANGELOG.md`)

| Documento | Papel no Projeto |
| :--- | :--- |
| [`CHANGELOG.md`](CHANGELOG.md) | Histórico detalhado de mudanças por rodada (Rodadas 01 a 05). |
| [`docs/auditoria-2026-12-22.md`](docs/auditoria-2026-12-22.md) | Auditoria das cinco frentes (growth, experiência, SEO, conversão, QA), referências e roadmap priorizado. |
| [`docs/DESIGN_SYSTEM.md`](docs/DESIGN_SYSTEM.md) | Tokens de cor AA/AAA, tipografia Montserrat, escala de raios `2/4/6/8px`, componentes e estados. |
| [`docs/DESIGN_INTELLIGENCE.md`](docs/DESIGN_INTELLIGENCE.md) | Base de evidências primárias (W3C, NN/g, Baymard, Google Search Central, Lei 13.267/2016, MEJ e Brandbook). |
| [`docs/SKILLS_PLAYBOOK_PTBR.md`](docs/SKILLS_PLAYBOOK_PTBR.md) | Tradução e adaptação prática em pt-BR das 6 skills externas de UI/UX e engenharia frontend. |
| [`docs/PERFORMANCE_REPORT.md`](docs/PERFORMANCE_REPORT.md) | Auditoria ao vivo das 38 vistas (5 breakpoints, claro/escuro, métricas locais, orçamento de ativos e QA). |
| [`docs/IMPROVEMENT_BACKLOG.md`](docs/IMPROVEMENT_BACKLOG.md) | Backlog priorizado (`P0–P3`) e registro anti-regressão de tudo o que já foi concluído. |
| [`docs/SEO_AUDIT.md`](docs/SEO_AUDIT.md) | Auditoria de SEO técnico/on-page/local, Schema.org e tabela dos 10 redirects `301` do blog WordPress. |
| [`docs/conversion-and-ads-strategy.md`](docs/conversion-and-ads-strategy.md) | Estratégia de conversão, Google Ads (`?v=` Message Match), LGPD Consent Mode v2 e hipóteses `H1–H6`. |
| [`docs/institutional-audit.md`](docs/institutional-audit.md) | Matriz de verificação factual e jurídica (dados confirmados vs. pendentes de aprovação pela Diretoria). |
| [`docs/blog-migration-batch1.md`](docs/blog-migration-batch1.md) | Pacote completo dos 10 artigos reais migrados do blog atual (`basejr.com.br`). |
| [`docs/asset-request-list.md`](docs/asset-request-list.md) | Lista priorizada de fotografias reais e ativos pendentes no acervo da Base Jr. |

---

## 5. O Que Ainda Falta Fazer (Backlog Priorizado)

Resumo operacional consolidado de [`docs/IMPROVEMENT_BACKLOG.md`](docs/IMPROVEMENT_BACKLOG.md), [`docs/institutional-audit.md`](docs/institutional-audit.md), [`docs/SEO_AUDIT.md`](docs/SEO_AUDIT.md) e [`docs/asset-request-list.md`](docs/asset-request-list.md):

### P0 — Bloqueadores Pré-Publicação (Antes de `PRODUCAO=1`)
- **`P0-1` Dados institucionais oficiais (`gerador/conteudo.py`):** confirmação formal pela Diretoria da Base Jr. para preencher `SITE['cnpj']`, `SITE['razao_social']`, horário de atendimento (se desejado), URL real do Perfil da Empresa no Google (GBP), vigência de vínculo FEJERS/Brasil Júnior e autorizações LGPD de uso de nome/marca dos clientes (ver [`docs/institutional-audit.md`](docs/institutional-audit.md)).
- **`P0-2` URLs limpas, redirects `301` e IDs de mensuração:** definir a política de hospedagem em `basejr.com.br` (alinhando links internos, `canonical` e `sitemap.xml` para URLs limpas sem `.html` ou com `.html`), configurar os **10 redirects `301`** das URLs antigas do WordPress (`/<slug>/` → `/blog/<slug>`, listados em [`docs/SEO_AUDIT.md`](docs/SEO_AUDIT.md)), configurar os IDs reais de GTM / GA4 / Clarity (disparando somente após aceite LGPD) e só então gerar a publicação com `PRODUCAO=1`.

### P1 — Alto Impacto (Pré-Campanha Google Ads e Pós-Staging)
- **`P1-1` Ligar o registro de pedidos (`SITE['form_endpoint']`):** o código está pronto e testado localmente; falta criar a planilha, definir o prazo de guarda e colar a URL, conforme [`docs/registro-de-pedidos.md`](docs/registro-de-pedidos.md).
- **`P1-2` Avaliações reais verificáveis:** coletar avaliações com nota real verificada (Google Business Profile ou pesquisa pós-projeto) para, somente então, habilitar exibição de estrelas `#FFD000` (sem jamais aplicar Review Schema autorreferente).
- **`P1-3` Auditoria remota sob HTTPS (4G + CPU 4×):** executar Lighthouse / PageSpeed Insights em staging/produção real (metas: `LCP ≤ 2,5 s`, `CLS < 0,1`, `Performance ≥ 90`, `Accessibility ≥ 95`) e monitorar CrUX em campo.

### P2 — Refinamentos Técnicos, Orçamento de Ativos e Acervo
- **`P2-1` Redimensionar logos para `2×` Retina:** otimizar dimensões naturais de `assets/img/institucional/*.webp` (`inst5`) e `assets/img/logos/*.webp` (`.mq8`) para reduzir ~50–60 KB transferidos em todas as páginas.
- **`P2-2` Limpeza de arquivos legados:** remover ativos da arquitetura antiga não referenciados pelas 47 páginas 2027 (`apple.css`, `site.css`, `apple.js`, `site.js` — mais de `355 KB` ociosos no repositório) e logos de parceiros órfãos se não forem mais usados.
- **`P2-3` Micro-polimentos do Playbook:** sincronizar `<meta name="theme-color">` na troca claro/escuro, adicionar `aria-busy="true"` durante envio real de formulário e `translate="no"` em `Base Jr.`.
- **`P2-4` Fotografias documentais reais no acervo:** buscar/produzir fotos reais de campo para `regularizacao-de-imovel.html` e `projeto-eletrico-e-hidrossanitario.html`, obras concluídas para o portfólio, fotos da equipe na sala 229 (CT/UFSM), versão maior dos renders de `projetos/analu.html` e capas `og:image` dedicadas (detalhes em [`docs/asset-request-list.md`](docs/asset-request-list.md)).
- **`P2-5` Evolução do Blog e `.pf-car` mobile:** observar uso pós-lançamento para avaliar filtros por categoria no Blog (acima de 12 artigos) e comportamento de toque exploratório nos cards do carrossel `.pf-car` no mobile.

### P3 — Experimentos e Hipóteses de Campo (`H1–H6`)
Dependem de volume real de tráfego (GA4 + Google Search Console + Microsoft Clarity sob consentimento; sem A/B prematuro):
- **`H1`:** impacto do foco em 1 CTA primário (`#C84305`, `4px`) na Hero e em `.eq27` sobre cliques qualificados e descoberta da Calculadora CUB-RS.
- **`H2`:** distribuição de cliques entre os 2 cards de serviço (Ciano vs. Cinza), cards do carrossel `.pf-car` e `Ver todos os projetos →`.
- **`H3`:** desempenho de *Message Match* (`?v=`) nas 5 LPs de Google Ads e taxa de passagem da Calculadora CUB-RS para o handoff de contato.
- **`H4`:** engajamento real no carrossel circular manual `#depoimentos` (card ativo Ciano) e cliques em `"Ver projeto →"`.
- **`H5 / H6`:** taxa de conversão dos 10 artigos migrados para as LPs (`sv.leia`) e eventual fricção no formulário de `contato.html`.

---

## 6. Skills Externas Utilizadas

As recomendações de engenharia de design, tipografia, acessibilidade, performance e microinterações foram auditadas a partir de **6 repositórios externos**, filtradas para a arquitetura estática HTML/CSS/JS vanilla e subordinadas integralmente ao Manual de Marca da Base Jr. A tradução e adaptação prática em português está consolidada em **[`docs/SKILLS_PLAYBOOK_PTBR.md`](docs/SKILLS_PLAYBOOK_PTBR.md)**.

| Skill / Repositório | Link Oficial | Contribuição Principal Aplicada ao Projeto |
| :--- | :--- | :--- |
| **impeccable** | [github.com/pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Diretrizes de rigor visual (`craft-floor`), destilação de excesso de texto (`distill`), tipografia (`typeset`), uso disciplinado de cor (`colorize`) e auditoria de interface (`audit`). |
| **unslop** | [github.com/heydamir/unslop](https://github.com/heydamir/unslop) | Eliminação de padrões genéricos ("AI slop"), corte de ornamentos redundantes, hierarquia limpa e regra matemática de *nested radius* (`inner = outer − padding`). |
| **emilkowalski/skills** | [github.com/emilkowalski/skills](https://github.com/emilkowalski/skills) | Engenharia de microinterações (`emil-design-eng`), curvas de *easing* (`cubic-bezier`), feedback tátil `:active { scale(0.97) }`, animações GPU-only (`transform`/`opacity`) e prevenção de layout shift (`CLS`). |
| **taste-skill** | [github.com/Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Direção de arte sóbria, clareza nos primeiros 3 segundos da Hero (`taste-copywriting`), rótulos de botão honestos e orçamento enxuto de performance/imagens. |
| **vercel-agent-skills** (`web-design-guidelines`) | [github.com/vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Regras web estáticas de semântica HTML, formulários mobile (anti-zoom iOS `>=16px`, `inputmode`, `aria-describedby`), `touch-action`, `overscroll-behavior`, `safe-area-inset` e primitivas nativas no modo escuro. |
| **ui-ux-pro-max-skill** | [github.com/nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Checklist de consistência de Design System, acessibilidade de foco em modais/dialogs (`lastOpener.focus()`), resiliência de layout em `360px` e padrões de usabilidade WCAG 2.2 AA. |

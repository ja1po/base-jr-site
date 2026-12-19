"""Dados de pior caso (skill break-ui). Só para teste: nunca vai para o site publicado.

Uso:  WORST=1 NO_AVIF=1 python3 build.py /home/claude/site_pior
Textos longos, mas plausíveis para a Base Jr (bairros reais de Santa Maria, nomes
compridos, serviços com nome técnico). Liga/desliga pela variável WORST.
"""
import conteudo as c

LONGO_PROJ = 'Reforma completa de sobrado geminado com ampliação dos fundos, mezanino e nova fachada'
LONGO_SERV = 'Regularização e aprovação de imóvel na Prefeitura'
LONGO_NOME = 'Maria Aparecida dos Santos Albuquerque de Vasconcellos'


def aplicar():
    # Projetos: título longo no primeiro, bairro comprido, área com 4 dígitos
    p0 = c.PROJETOS[0]
    p0['titulo'] = LONGO_PROJ
    p0['bairro'] = 'Nossa Senhora de Lourdes'
    p0['area_m2'] = 1250
    p0['label'] = 'Residencial multifamiliar'
    p0['tags'] = ['Residencial multifamiliar', 'Ampliação e retrofit', 'Aprovação na Prefeitura']
    for d in c.DESTAQUES[:1]:
        d['titulo'] = LONGO_PROJ
        d['cat'] = 'Residencial multifamiliar'
    # Serviços: título longo no card da home e na opção do formulário
    c.HOME_SERV[0]['titulo'] = LONGO_SERV
    c.SERVICOS_FORM[0]['titulo'] = LONGO_SERV
    c.SERVICOS_FORM[0]['label'] = LONGO_SERV
    # Depoimentos: nome e função compridos
    for k in list(c.DEPOIMENTOS)[:2]:
        c.DEPOIMENTOS[k]['nome'] = LONGO_NOME
        c.DEPOIMENTOS[k]['servico'] = 'Cliente de projeto residencial com regularização na Prefeitura'
    # Blog: título longo
    if c.POSTS:
        c.POSTS[0]['titulo'] = 'Quanto custa construir uma casa em Santa Maria em 2026: custo por metro quadrado, taxas da Prefeitura e o que ninguém conta'

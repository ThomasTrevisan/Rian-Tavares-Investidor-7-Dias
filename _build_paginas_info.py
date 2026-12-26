"""Páginas de informação (não de venda) do Rian para o Google e a IA do Google. 23/11/2026, pela verificação da skill search
(pasta search-work-rian/ do Claude Code), receita igual à da Thaize.

  /quem-e-rian-tavares   trajetória, formação, certificações, livros, como ele ensina
  /cursos-rian-tavares   o que tem em cada curso, preço, garantia, acesso, perguntas antes de comprar
  /atendimento           suporte, acesso que não chegou, garantia e reembolso (só publica com o WhatsApp confirmado pelo Thomas)

Regra do Thomas: páginas de venda e de captação não mudam. Estas são novas e só de informação. Visual e CSS da /i7d/.

Fontes dos fatos (nada inventado):
- /links/ (bio oficial no site): economista, CFP, professor de MBA, Bahia Asset (crédito offshore), SPX Capital (renda fixa e
  derivativos em dólar e euro), sócio de uma das maiores instituições financeiras do país, mesa de renda fixa da assessoria,
  quase R$ 5 bilhões por mês, mais de 300 palestras, CEO da Hedge Consultoria e do Café com Seu Dinheiro, +2 milhões de seguidores.
- Story "Quem sou eu" gravado pelo Rian: pai taxista, mãe dona de casa, aula de violão aos 13, bolsa integral no IBMEC do Rio,
  1º lugar da formatura, entrou como assessor e virou sócio depois de 3 anos, Instagram desde 2020, C6 Bank, Binance,
  General Motors e WhatsApp, Ultraman 2 vezes, "dinheiro é tempo".
- Certificações CFP, CGA, CEA, CPA-20 e PQO confirmadas pelo Rian (07/07/2026). +14 anos e +10 mil alunos (regras do Thomas).
- /i7d/ e /ipp/: aulas, preços, 15 dias de garantia, acesso por e-mail da Hubla, pagamento pela Hub.la, aviso de que não é
  recomendação personalizada. /obrigado/: e-mail da Hubla com o acesso, caixa de spam.
- 26/12/2026: a /i7d/ passou a vender o Sistema Multiplicador (R$ 289 ou 12x R$ 29,37; garantia de 7 dias incondicional e 30 condicional), fonte VSL do
  perpétuo e oferta na Hubla. O treinamento Investidor em 7 Dias vem dentro dele. Quem comprou o curso avulso tem 15 dias de garantia.
Nunca citar a XP (regra do Rian). Sem promessa de rendimento e sem recomendação personalizada (CVM).

Uso: python3 -I _build_paginas_info.py            (gera quem-e-rian-tavares/ e cursos-rian-tavares/)
     python3 -I _build_paginas_info.py atendimento (gera também atendimento/, só depois do WhatsApp confirmado)
"""
import html
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
LP = 'https://lp.riantavares.com.br'
WHATS_SUPORTE = '5511955056319'  # suporte ao aluno confirmado pelo Thomas em 23/11/2026

SAMEAS = ['https://www.instagram.com/falecomrian/', 'https://www.youtube.com/@falecomrian', 'https://www.riantavares.com.br/']
PESSOA_ID = f'{LP}/quem-e-rian-tavares/#rian'
PESSOA = {
    '@type': 'Person', '@id': PESSOA_ID, 'name': 'Rian Tavares', 'alternateName': 'falecomrian',
    'jobTitle': 'Economista, planejador financeiro certificado (CFP) e professor de investimentos',
    'url': f'{LP}/quem-e-rian-tavares/', 'image': f'{LP}/img/rian-sentado.webp',
    'description': ('Economista e investidor com mais de 14 anos de mercado financeiro. Foi sócio de uma das maiores '
                    'instituições financeiras do país, onde movimentava quase R$ 5 bilhões por mês. Autor de 2 livros, '
                    'professor de MBA e criador do Sistema Multiplicador e do Invista Para Prosperar.'),
    'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'IBMEC'},
    'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'name': n} for n in
                      ['CFP (Certified Financial Planner)', 'CGA (Certificação de Gestores ANBIMA)', 'CEA (Certificação de Especialista em Investimentos ANBIMA)', 'CPA-20', 'PQO']],
    'knowsAbout': ['investimentos', 'renda fixa', 'Tesouro Direto', 'educação financeira', 'reserva de emergência',
                   'fundos imobiliários', 'ações', 'investimentos no exterior'],
    'worksFor': [{'@type': 'Organization', 'name': 'Hedge Consultoria'}, {'@type': 'Organization', 'name': 'Café com Seu Dinheiro'}],
    'sameAs': SAMEAS,
}
CURSOS = [
    {'@type': 'Course', '@id': f'{LP}/cursos-rian-tavares/#sistema-multiplicador', 'name': 'Sistema Multiplicador',
     'description': 'Para quem guarda dinheiro e quer começar a investir do zero. Reúne a Assessor.IA, o Treinamento Investidor em 7 Dias e acompanhamento ao vivo toda semana com o Rian Tavares.',
     'url': f'{LP}/i7d/', 'inLanguage': 'pt-BR', 'provider': {'@id': PESSOA_ID},
     'offers': {'@type': 'Offer', 'price': '289.00', 'priceCurrency': 'BRL', 'category': 'Paid', 'url': f'{LP}/i7d/'},
     'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'Online', 'instructor': {'@id': PESSOA_ID}}},
    {'@type': 'Course', '@id': f'{LP}/cursos-rian-tavares/#ipp', 'name': 'Invista Para Prosperar',
     'description': 'Curso completo de investimentos do Rian Tavares, do zero ao avançado. 35 aulas em 5 módulos, renda fixa, ações, fundos imobiliários e investimentos no exterior.',
     'url': f'{LP}/ipp/', 'inLanguage': 'pt-BR', 'provider': {'@id': PESSOA_ID},
     'offers': {'@type': 'Offer', 'price': '1997.00', 'priceCurrency': 'BRL', 'category': 'Paid', 'url': f'{LP}/ipp/'},
     'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'Online', 'instructor': {'@id': PESSOA_ID}}},
]


def e(t):
    return html.escape(t, quote=False)


def estilos_i7d():
    h = (REPO / 'i7d' / 'index.html').read_text(encoding='utf-8')
    head = h[:h.index('</head>')]
    return ''.join(re.findall(r'<style>.*?</style>\n?', head, re.S))


CSS = """<style>
  /* páginas de informação: visual da /i7d/ */
  .pi-topo { background: var(--ink-deepest); padding: 16px 24px; }
  .pi-topo-in { max-width: 1180px; margin: 0 auto; display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; }
  .pi-topo a.marca { font-weight: 700; letter-spacing: -0.02em; color: var(--text-paper); font-size: 17px; }
  .pi-topo nav { display: flex; gap: 18px; flex-wrap: wrap; }
  .pi-topo nav a { color: var(--text-paper-dim); font-size: 14px; }
  .pi-topo nav a[aria-current] { color: var(--terra-bright); }
  .pi-hero { background: var(--ink-deep); color: var(--text-paper); padding: clamp(48px, 7vw, 96px) 24px; }
  .pi-hero-in { max-width: 1180px; margin: 0 auto; display: grid; grid-template-columns: 1.25fr 0.75fr; gap: 56px; align-items: center; }
  .pi-hero.sem-foto .pi-hero-in { grid-template-columns: 1fr; max-width: 880px; }
  .pi-hero h1 { font-weight: 600; font-size: clamp(32px, 4.4vw, 54px); line-height: 1.08; letter-spacing: -0.03em; margin: 6px 0 20px; color: var(--text-paper); }
  .pi-hero p.sub { font-size: clamp(16px, 1.55vw, 19px); line-height: 1.65; color: var(--text-paper-dim); }
  .pi-hero p.sub strong { color: var(--text-paper); }
  .pi-foto { border-radius: var(--radius-xl); overflow: hidden; aspect-ratio: 4 / 5; border: 1px solid rgba(77, 190, 219, 0.25); }
  .pi-foto img { width: 100%; height: 100%; object-fit: cover; object-position: center 20%; }
  .pi-numeros { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: 34px; }
  .pi-numeros div { border: 1px solid rgba(77, 190, 219, 0.25); border-radius: var(--radius-lg); padding: 16px 12px; text-align: center; }
  .pi-numeros b { display: block; font-weight: 600; font-size: 24px; letter-spacing: -0.02em; color: var(--terra-bright); }
  .pi-numeros span { font-size: 13px; color: var(--text-paper-dim); line-height: 1.4; display: block; margin-top: 4px; }
  .pi-texto { max-width: 760px; margin: 0 auto; }
  .pi-texto h2 { font-weight: 600; font-size: clamp(25px, 2.8vw, 34px); line-height: 1.15; letter-spacing: -0.025em; margin: 52px 0 16px; }
  .pi-texto h2:first-child { margin-top: 0; }
  .pi-texto h3 { font-weight: 600; font-size: 20px; letter-spacing: -0.02em; margin: 28px 0 10px; }
  .pi-texto p, .pi-texto li { font-size: 17px; line-height: 1.75; color: var(--ink-soft); }
  .pi-texto p { margin: 0 0 16px; }
  .pi-texto ul { margin: 0 0 18px 20px; }
  .pi-texto li { margin-bottom: 6px; }
  .pi-texto a { color: var(--terra); font-weight: 600; text-decoration: underline; text-underline-offset: 3px; }
  .section-dark .pi-texto h2, .section-dark .pi-texto h3 { color: var(--text-paper); }
  .section-dark .pi-texto p, .section-dark .pi-texto li { color: var(--text-paper-dim); }
  .section-dark .pi-texto a { color: var(--terra-bright); }
  .pi-citacao { border-left: 3px solid var(--terra); padding: 4px 0 4px 20px; margin: 26px 0; font-size: 21px; line-height: 1.45; letter-spacing: -0.015em; color: var(--ink); }
  .pi-cards { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin: 26px 0 8px; }
  .pi-card { background: var(--paper-light); border: 1px solid var(--paper-deep); border-radius: var(--radius-lg); padding: 24px; }
  .pi-card h3 { margin-top: 0; color: var(--ink); }
  .pi-card p, .pi-card li { font-size: 16px; }
  .pi-card .preco { font-weight: 600; color: var(--ink); }
  .pi-faq { max-width: 820px; margin: 34px auto 0; display: grid; gap: 10px; }
  .pi-faq details { background: var(--paper-light); border: 1px solid var(--paper-deep); border-radius: var(--radius-md); padding: 0 20px; }
  .pi-faq summary { cursor: pointer; list-style: none; padding: 18px 0; font-weight: 600; font-size: 17px; color: var(--ink); }
  .pi-faq summary::-webkit-details-marker { display: none; }
  .pi-faq details p { padding: 0 0 18px; font-size: 16.5px; line-height: 1.7; color: var(--ink-soft); }
  .pi-faq details a { color: var(--terra); font-weight: 600; }
  .pi-links { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 22px; }
  .pi-links a { text-decoration: none !important; border: 1px solid var(--terra); border-radius: 999px; padding: 10px 18px; font-size: 14px; }
  .pi-centro { text-align: center; }
  @media (max-width: 900px) {
    .pi-hero-in { grid-template-columns: 1fr; gap: 28px; }
    .pi-foto { order: -1; aspect-ratio: 4 / 3; }
    .pi-numeros { grid-template-columns: repeat(2, 1fr); }
    .pi-cards { grid-template-columns: 1fr; }
    .pi-texto p, .pi-texto li { font-size: 16.5px; }
    .pi-citacao { font-size: 19px; }
  }
</style>
"""

MENU = [('/quem-e-rian-tavares/', 'Quem é o Rian'), ('/cursos-rian-tavares/', 'Cursos'), ('/sistema-multiplicador-rian-tavares/', 'Sistema Multiplicador'), ('/atendimento/', 'Atendimento')]


def topo(atual):
    itens = [(u, t) for u, t in MENU if u != '/atendimento/' or WHATS_SUPORTE or atual == '/atendimento/']
    links = ''.join(f'<a href="{u}"{" aria-current=\"page\"" if u == atual else ""}>{t}</a>' for u, t in itens)
    return f'<header class="pi-topo"><div class="pi-topo-in"><a class="marca" href="/quem-e-rian-tavares/">Rian Tavares</a><nav>{links}</nav></div></header>'


RODAPE = """<footer class="footer">
  <div class="footer-brand">Rian Tavares</div>
  <div>© 2026 Rian Tavares · Todos os direitos reservados</div>
  <nav class="footer-links">
    <a href="/quem-e-rian-tavares/">Quem é Rian Tavares</a>
    <a href="/cursos-rian-tavares/">Cursos</a>
    <a href="/sistema-multiplicador-rian-tavares/">Sistema Multiplicador</a>
    <a href="https://www.instagram.com/falecomrian/">Instagram @falecomrian</a>
  </nav>
  <p class="footer-disclaimer">
    O conteúdo do Rian Tavares é educação financeira. Não é recomendação de investimento personalizada e não substitui um profissional que conheça a sua situação. Rentabilidade passada não garante rentabilidade futura.
  </p>
</footer>"""


def faq_ld(itens):
    return {'@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': p, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', r)}} for p, r in itens]}


def faq_html(itens):
    return '<div class="pi-faq">' + ''.join(f'<details><summary>{e(p)}</summary><p>{r}</p></details>' for p, r in itens) + '</div>'


def pagina(pasta, titulo, descricao, ld, corpo, imagem='/img/og-rian.webp'):
    url = f'{LP}/{pasta}/'
    grafo = {'@context': 'https://schema.org', '@graph': ld}
    s = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<!-- Página gerada por _build_paginas_info.py (visual da /i7d/). Mudança feita direto aqui some na próxima geração. -->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(titulo)}</title>
<meta name="description" content="{e(descricao)}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0c0e13">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Rian Tavares">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(descricao)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{LP}{imagem}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">{json.dumps(grafo, ensure_ascii=False)}</script>
{estilos_i7d()}{CSS}</head>
<body>
{topo('/' + pasta + '/')}
<main>
{corpo}
</main>
{RODAPE}
<script>
  (function () {{
    var q = new URLSearchParams(location.search);
    try {{ navigator.sendBeacon("/api/hit", JSON.stringify({{ page: "/{pasta}/", utm_source: q.get("utm_source") || "", utm_medium: q.get("utm_medium") || "", utm_campaign: q.get("utm_campaign") || "", utm_content: q.get("utm_content") || "", utm_term: q.get("utm_term") || "", ref: document.referrer || "" }})); }} catch (e) {{}}
  }})();
</script>
</body>
</html>
'''
    txt = re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->', '', s, flags=re.S)
    assert '—' not in txt and '–' not in txt, f'travessão em {pasta}'
    assert not re.search(r'\bXP\b', txt), f'XP em {pasta}'
    assert 'escritório' not in txt.lower(), f'escritório em {pasta}'
    assert 'pay.hub.la' not in txt
    (REPO / pasta).mkdir(exist_ok=True)
    (REPO / pasta / 'index.html').write_text(s, encoding='utf-8')
    print('ok ->', REPO / pasta / 'index.html')


def breadcrumb(pasta, nome):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Rian Tavares', 'item': f'{LP}/'},
        {'@type': 'ListItem', 'position': 2, 'name': nome, 'item': f'{LP}/{pasta}/'}]}


def link_atendimento(texto='página de atendimento'):
    return f'<a href="/atendimento/">{texto}</a>' if WHATS_SUPORTE else texto


# ------------------------------------------------------------------ /quem-e-rian-tavares
def quem_e():
    faq = [
        ('Quem é Rian Tavares?',
         'Rian Tavares é economista e investidor, com mais de 14 anos de mercado financeiro. Passou pela Bahia Asset e pela SPX Capital, '
         'foi sócio de uma das maiores instituições financeiras do país, onde liderou a mesa de renda fixa da assessoria e movimentava quase '
         'R$ 5 bilhões por mês. É planejador financeiro certificado (CFP), autor de 2 livros, professor de MBA e ensina investimentos no '
         'Instagram @falecomrian, no Sistema Multiplicador e no Invista Para Prosperar.'),
        ('Rian Tavares é confiável?',
         'A trajetória dele é pública. Formado em Economia pelo IBMEC com bolsa integral, trabalhou na Bahia Asset e na SPX Capital e foi sócio '
         'de uma das maiores instituições financeiras do país. Tem as certificações CFP, CGA, CEA, CPA-20 e PQO, escreveu 2 livros e já ensinou '
         'mais de 10 mil alunos. Tudo o que ele vende tem garantia, com o dinheiro devolvido se você pedir dentro do prazo, e o pagamento '
         'é feito pela Hubla, uma plataforma conhecida de cursos online.'),
        ('Onde o Rian Tavares trabalhou?',
         'Começou como estagiário na Bahia Asset, na mesa de crédito offshore. Depois foi para a SPX Capital, operando renda fixa e derivativos em '
         'dólar e euro. Em seguida entrou como assessor de investimentos numa das maiores instituições financeiras do país, virou sócio 3 anos '
         'depois e liderou a mesa de renda fixa da assessoria. Hoje é CEO da Hedge Consultoria e do Café com Seu Dinheiro.'),
        ('Quais livros o Rian Tavares escreveu?',
         'Dois livros sobre economia e investimentos: "A Renda? É Fixa. O Preço? Não", sobre renda fixa, e "Não Existe Almoço Grátis", sobre economia.'),
        ('Quais são as certificações do Rian Tavares?',
         'CFP (planejador financeiro certificado), CGA (gestor de fundos certificado pela ANBIMA), CEA, CPA-20 e PQO.'),
        ('Rian Tavares tem página no Reclame Aqui?',
         'Não como empresa. As reclamações que citam os cursos dele aparecem na página da Hubla, a plataforma que vende os cursos, e as que '
         'consultamos em novembro de 2026 estavam todas respondidas. Quase todas falam de acesso, suporte ou reembolso. Para isso, o caminho é o suporte '
         f'oficial{" da " + link_atendimento() if WHATS_SUPORTE else ""}, e as compras têm garantia.'),
        ('O Rian Tavares faz recomendação de investimento?',
         'Não. O que ele faz é ensinar. Nos cursos e no Instagram ele explica como cada investimento funciona e como montar uma carteira de acordo '
         'com o seu perfil, mas não diz o que cada pessoa deve comprar. A decisão é sempre de quem investe.'),
        ('Qual é o Instagram do Rian Tavares?',
         'É o <a href="https://www.instagram.com/falecomrian/">@falecomrian</a>. Ele também publica no YouTube, no canal '
         '<a href="https://www.youtube.com/@falecomrian">@falecomrian</a>.'),
        ('Quais são os cursos do Rian Tavares?',
         'São 2. O <a href="/i7d/">Sistema Multiplicador</a>, para quem guarda dinheiro e quer começar a investir com a Assessor.IA, o treinamento Investidor em 7 Dias e acompanhamento ao vivo, e o '
         '<a href="/ipp/">Invista Para Prosperar</a>, o curso completo, do zero ao avançado. A comparação está em '
         '<a href="/cursos-rian-tavares/">Cursos do Rian Tavares</a>.'),
    ]
    corpo = f'''<section class="pi-hero">
  <div class="pi-hero-in">
    <div>
      <span class="section-eyebrow" style="color: var(--terra-bright);">Quem é Rian Tavares</span>
      <h1>Rian Tavares, economista e investidor com mais de 14 anos de mercado financeiro</h1>
      <p class="sub">Foi sócio de uma das maiores instituições financeiras do país, onde <strong>movimentava quase R$ 5 bilhões por mês</strong>. Hoje ensina pessoas comuns a investir o seu dinheiro com segurança, começando do zero, no Instagram <strong>@falecomrian</strong>, no Sistema Multiplicador e no Invista Para Prosperar.</p>
      <div class="pi-numeros">
        <div><b>+14 anos</b><span>de mercado financeiro</span></div>
        <div><b>R$ 5 bi</b><span>movimentava quase isso por mês</span></div>
        <div><b>+10 mil</b><span>alunos</span></div>
        <div><b>2 livros</b><span>sobre economia e investimentos</span></div>
      </div>
    </div>
    <div class="pi-foto"><img src="/img/rian-sentado.webp" alt="Rian Tavares, economista e investidor" width="800" height="1000" fetchpriority="high"></div>
  </div>
</section>

<section class="section section-paper">
  <div class="pi-texto">
    <h2>De onde ele veio</h2>
    <p>Rian Tavares vem de uma família muito humilde. O pai era taxista e a mãe, dona de casa. O primeiro dinheiro dele veio aos 13 anos, dando aula de violão.</p>
    <p>Aos 18, sem dinheiro para pagar a faculdade, conquistou uma bolsa integral no IBMEC, no Rio de Janeiro, onde se formou em Economia como primeiro lugar da turma. Durante o curso chegou a dar monitoria de 8 matérias no mesmo semestre para ganhar dinheiro.</p>

    <h2>A carreira no mercado financeiro</h2>
    <p>O primeiro emprego no mercado foi como estagiário na Bahia Asset, na mesa de crédito offshore. Depois foi para a SPX Capital, onde operava títulos de renda fixa e derivativos em dólar e euro de países como Brasil, Turquia, México, Colômbia e Estados Unidos. Ele chama essa fase de "quase um MBA remunerado".</p>
    <p>Em seguida entrou como assessor de investimentos numa das maiores instituições financeiras do país. Três anos depois virou sócio. Lá liderou a mesa de renda fixa da assessoria, movimentava quase R$ 5 bilhões por mês e cuidou da relação com os maiores clientes e empresas do Brasil. Foram cerca de 7 anos falando direto com o investidor, o que ensinou a ele o lado psicológico de quem investe.</p>

    <h2>Formação e certificações</h2>
    <ul>
      <li>Economia pelo IBMEC, com bolsa integral, primeiro lugar da formatura</li>
      <li>CFP, planejador financeiro certificado</li>
      <li>CGA, gestor de fundos certificado pela ANBIMA</li>
      <li>CEA, CPA-20 e PQO</li>
      <li>Professor de MBA</li>
    </ul>

    <h2>Livros</h2>
    <p>Rian é autor de 2 livros, à venda na Amazon. "A Renda? É Fixa. O Preço? Não" explica a renda fixa, o investimento mais conhecido do Brasil, inclusive por que o preço de um título muda antes do vencimento. "Não Existe Almoço Grátis" explica economia para quem quer investir e entender o mundo.</p>

    <h2>O que ele faz hoje</h2>
    <p>É CEO da Hedge Consultoria e do Café com Seu Dinheiro, portal de economia e negócios com mais de 580 mil seguidores. Começou o Instagram em 2020 e hoje soma mais de 2 milhões de seguidores nas redes. Já deu mais de 300 palestras para investidores em todo o Brasil, e empresas como C6 Bank, Binance, General Motors e WhatsApp já trabalharam com ele.</p>
    <p>Fora do mercado, é triatleta amador. Completou o Ultraman 2 vezes, uma prova de 10 km nadando, 420 km pedalando e 84 km correndo.</p>
  </div>
</section>

<section class="section section-paper-warm">
  <div class="pi-texto">
    <h2>Como o Rian ensina a investir</h2>
    <p>Depois de anos atendendo os clientes mais ricos do país, ele viu de perto o que separa quem investe bem de quem deixa o dinheiro parado. É isso que ele ensina.</p>
    <ul>
      <li>Entender o básico antes de querer o avançado</li>
      <li>Saber o seu perfil de investidor antes de escolher o produto</li>
      <li>Aprender a ler o cenário, em vez de decorar dicas</li>
      <li>Seguir um caminho passo a passo, em vez de um amontoado de aulas</li>
    </ul>
    <p class="pi-citacao">"Se você não valoriza o seu dinheiro, indiretamente está desvalorizando o seu tempo."</p>
    <p>O conteúdo dele é educação financeira. Ele explica como cada investimento funciona e como montar uma carteira para o seu perfil, mas a decisão de onde colocar o dinheiro é sempre de quem investe.</p>
    <div class="pi-links">
      <a href="/cursos-rian-tavares/">Conheça os cursos</a>
      <a href="https://www.instagram.com/falecomrian/">Instagram @falecomrian</a>
      <a href="https://www.youtube.com/@falecomrian">YouTube</a>
    </div>
  </div>
</section>

<section class="section section-paper">
  <div class="pi-texto pi-centro"><h2>Perguntas sobre o Rian Tavares</h2></div>
  {faq_html(faq)}
</section>'''
    ld = [PESSOA,
          {'@type': 'ProfilePage', '@id': f'{LP}/quem-e-rian-tavares/', 'url': f'{LP}/quem-e-rian-tavares/', 'name': 'Quem é Rian Tavares',
           'inLanguage': 'pt-BR', 'dateModified': '2026-12-26', 'mainEntity': {'@id': PESSOA_ID}},
          faq_ld(faq), breadcrumb('quem-e-rian-tavares', 'Quem é Rian Tavares')]
    pagina('quem-e-rian-tavares', 'Quem é Rian Tavares | Economista, investidor e professor de investimentos',
           'Rian Tavares é economista, planejador financeiro certificado (CFP) e investidor com mais de 14 anos de mercado. Foi sócio de uma das maiores instituições financeiras do país e é autor de 2 livros.',
           ld, corpo, imagem='/img/rian-sentado.webp')


# ------------------------------------------------------------------ /cursos-rian-tavares
def cursos():
    faq = [
        ('O curso do Rian Tavares é bom? Vale a pena?',
         'Depende de onde você está. Os cursos foram feitos para quem quer aprender a investir o seu dinheiro começando do zero, sem termo técnico. '
         'Quem nunca investiu costuma começar pelo Sistema Multiplicador, que tem a Assessor.IA, o treinamento passo a passo e aula ao vivo toda semana. Quem quer '
         'estudar investimentos a fundo vai para o Invista Para Prosperar. Os 2 têm garantia, então dá para '
         'assistir, testar e pedir o dinheiro de volta se não for para você.'),
        ('O curso do Rian Tavares é confiável?',
         'O Rian tem mais de 14 anos de mercado financeiro, foi sócio de uma das maiores instituições financeiras do país e é planejador financeiro '
         'certificado (CFP). Os cursos são vendidos pela Hubla, que manda o acesso por e-mail logo depois da compra, e têm garantia. '
         'São 7 dias incondicionais no Sistema Multiplicador, mais 30 dias condicionais, e 15 dias no Invista Para Prosperar.'),
        ('Quanto custa o curso do Rian Tavares?',
         'Nas páginas oficiais, em dezembro de 2026, o Sistema Multiplicador custa R$ 289 à vista ou 12x de R$ 29,37, e o Invista Para Prosperar '
         'custa R$ 1.997 à vista ou 12x de R$ 202,91. O valor de cada um está sempre na página do curso, que pode ter condições especiais em '
         'algumas épocas do ano.'),
        ('Qual a diferença entre o Sistema Multiplicador e o Invista Para Prosperar?',
         'O Sistema Multiplicador é para começar. A Assessor.IA monta um plano com base no seu objetivo, o treinamento Investidor em 7 Dias mostra o '
         'passo a passo na tela e o Rian tira dúvidas ao vivo toda semana. O Invista Para Prosperar é o curso completo, com 35 aulas em 5 módulos, a AssessorIA, 6 meses '
         'de aulas ao vivo com o Rian e suporte da equipe por 1 ano.'),
        ('O que é o Sistema Multiplicador do Rian Tavares?',
         'É o programa do Rian para quem guarda dinheiro na poupança, na caixinha ou na conta e quer aprender a investir. Tem 3 partes, a Assessor.IA, que '
         'responde dúvidas 24 horas por dia, o Treinamento Investidor em 7 Dias e o acompanhamento ao vivo toda semana. Custa R$ 289 à vista ou 12x de '
         'R$ 29,37, pago uma única vez, com acesso vitalício. Está na <a href="/i7d/">página do Sistema Multiplicador</a>.'),
        ('Onde encontro o curso Investidor em 7 Dias?',
         'Hoje ele vem dentro do <a href="/i7d/">Sistema Multiplicador</a>, junto com a Assessor.IA e o acompanhamento ao vivo. Ele também está incluído no Invista Para Prosperar.'),
        ('O meu dinheiro fica com o Rian?',
         'Não. O seu dinheiro fica na sua conta, no seu nome, do início ao fim. O que o Rian ensina é como investir, e quem faz cada operação é você.'),
        ('Preciso ter muito dinheiro para começar?',
         'Não. Dá para começar com pouco. No Tesouro Direto, por exemplo, há títulos a partir de uns R$ 30. O que os cursos ensinam é onde colocar '
         'o que você tem e por quê.'),
        ('O curso diz em qual investimento eu devo colocar o meu dinheiro?',
         'O Rian ensina como cada investimento funciona e como montar uma carteira de acordo com o seu perfil. No Sistema Multiplicador, a Assessor.IA '
         'também monta um plano educativo a partir das suas respostas. A escolha final é sua. Os cursos são educação financeira e não substituem um profissional que conheça a sua situação.'),
        ('Como eu recebo o acesso depois de comprar?',
         'Assim que o pagamento é confirmado, a Hubla manda um e-mail com o login para você criar a sua senha e entrar nas aulas. Se o e-mail não '
         f'aparecer em poucos minutos, olhe a caixa de spam e a aba Promoções. Se mesmo assim não chegar, fale com o suporte{" na " + link_atendimento() if WHATS_SUPORTE else ""}.'),
        ('Por quanto tempo eu tenho acesso?',
         'O acesso aos 2 é vitalício. Você paga uma vez e assiste quantas vezes quiser, incluindo as atualizações.'),
        ('Como funciona a garantia e o reembolso?',
         'No Sistema Multiplicador são duas garantias. Nos primeiros 7 dias você pede o reembolso sem explicar o motivo. Até 30 dias, a garantia vale para quem usou a Assessor.IA, o '
         'treinamento e o acompanhamento e mesmo assim não conseguiu começar a investir. No Invista Para Prosperar são 15 dias de garantia incondicional. '
         f'O valor volta integral.{" O passo a passo está na " + link_atendimento() + "." if WHATS_SUPORTE else ""}'),
    ]
    corpo = f'''<section class="pi-hero sem-foto">
  <div class="pi-hero-in">
    <div>
      <span class="section-eyebrow" style="color: var(--terra-bright);">Cursos do Rian Tavares</span>
      <h1>Os cursos de investimentos do Rian Tavares</h1>
      <p class="sub">São 2 opções, as 2 com <strong>acesso vitalício</strong> e <strong>garantia</strong>. O Sistema Multiplicador é o primeiro passo para quem guarda dinheiro e ainda não investe. O Invista Para Prosperar é o caminho completo, do zero ao avançado.</p>
    </div>
  </div>
</section>

<section class="section section-paper">
  <div class="pi-texto">
    <h2>O que tem em cada curso</h2>
    <div class="pi-cards">
      <div class="pi-card">
        <h3>Sistema Multiplicador</h3>
        <p>Para quem guarda dinheiro na poupança, na caixinha ou na conta e quer começar a investir.</p>
        <ul>
          <li>Assessor.IA, a IA do Rian que faz 9 perguntas, monta o seu plano e tira dúvidas 24 horas por dia</li>
          <li>Treinamento Investidor em 7 Dias, o passo a passo na tela, do zero</li>
          <li>Acompanhamento ao vivo com o Rian toda semana e suporte da equipe</li>
          <li>Imersão Efeito Multiplicador em Dólar</li>
          <li>Placar Multiplicador e Efeito Multiplicador Eterno</li>
        </ul>
        <p>Pagamento único, com acesso vitalício. Garantia de 7 dias incondicional e de 30 dias condicional.</p>
        <p class="preco">R$ 289 à vista ou 12x de R$ 29,37</p>
        <p><a href="/i7d/">Ver a página do Sistema Multiplicador</a></p>
        <p><a href="/sistema-multiplicador-rian-tavares/">Perguntas sobre o Sistema Multiplicador</a></p>
      </div>
      <div class="pi-card">
        <h3>Invista Para Prosperar</h3>
        <p>O curso completo do Rian, para quem quer ir além da primeira carteira e construir patrimônio com método.</p>
        <ul>
          <li>35 aulas em 5 módulos, do zero ao avançado</li>
          <li>Renda fixa, ações, fundos imobiliários e investimentos no exterior</li>
          <li>AssessorIA, a IA do Rian para tirar dúvidas a qualquer hora</li>
          <li>Planilhas e calculadoras</li>
          <li>6 meses de aulas ao vivo com o Rian e suporte da equipe por 1 ano</li>
        </ul>
        <p>Já inclui o Investidor em 7 Dias e os 2 livros do Rian em versão digital. Garantia de 15 dias.</p>
        <p class="preco">R$ 1.997 à vista ou 12x de R$ 202,91</p>
        <p><a href="/ipp/">Ver a página do Invista Para Prosperar</a></p>
      </div>
    </div>
    <p style="font-size: 14px;">Valores das páginas oficiais em dezembro de 2026. O preço de cada curso está sempre na página dele.</p>

    <h2>Qual escolher</h2>
    <p>Se você nunca investiu e quer sair da poupança rápido, comece pelo <strong>Sistema Multiplicador</strong>. A Assessor.IA monta o seu plano, o treinamento mostra cada passo e você tira as dúvidas ao vivo toda semana.</p>
    <p>Se você quer aprender tudo, inclusive renda variável e investimento no exterior, em 35 aulas, o <strong>Invista Para Prosperar</strong> é o mais completo.</p>

    <h2>Como funciona a compra</h2>
    <p>O pagamento é feito pela Hubla, no cartão em até 12x ou no PIX. Logo depois da confirmação chega um e-mail da Hubla com o acesso. Você cria a sua senha e já pode assistir pelo celular, tablet ou computador.</p>
    <p>O Sistema Multiplicador tem 7 dias de garantia incondicional, mais 30 dias de garantia condicional para quem usou tudo e não conseguiu começar a investir. O Invista Para Prosperar tem 15 dias de garantia incondicional.</p>

    <h2>Quem ensina</h2>
    <p>Os cursos são do <a href="/quem-e-rian-tavares/">Rian Tavares</a>, economista e planejador financeiro certificado (CFP), com mais de 14 anos de mercado financeiro. Ele foi sócio de uma das maiores instituições financeiras do país, onde movimentava quase R$ 5 bilhões por mês, e já ensinou mais de 10 mil alunos.</p>
  </div>
</section>

<section class="section section-paper-warm">
  <div class="pi-texto pi-centro"><h2>Perguntas antes de comprar</h2></div>
  {faq_html(faq)}
</section>'''
    ld = [PESSOA] + CURSOS + [
        {'@type': 'WebPage', '@id': f'{LP}/cursos-rian-tavares/', 'url': f'{LP}/cursos-rian-tavares/', 'name': 'Cursos do Rian Tavares',
         'inLanguage': 'pt-BR', 'dateModified': '2026-12-26', 'about': [{'@id': c['@id']} for c in CURSOS], 'author': {'@id': PESSOA_ID}},
        faq_ld(faq), breadcrumb('cursos-rian-tavares', 'Cursos do Rian Tavares')]
    pagina('cursos-rian-tavares', 'Cursos do Rian Tavares | Sistema Multiplicador e Invista Para Prosperar',
           'Sistema Multiplicador e Invista Para Prosperar, os cursos de investimentos do Rian Tavares. O que tem em cada um, quanto custam, como recebe o acesso e como funciona a garantia.',
           ld, corpo)


# ------------------------------------------------------------------ /atendimento
def atendimento():
    assert WHATS_SUPORTE, 'Falta o WhatsApp do suporte confirmado pelo Thomas'
    num = WHATS_SUPORTE
    vis = f'({num[2:4]}) {num[4:9]}-{num[9:]}'
    wa = f'https://wa.me/{num}'
    faq = [
        ('Como falar com o suporte do Rian Tavares?',
         f'Pelo WhatsApp oficial do suporte, <a href="{wa}">{vis}</a>. É por ele que a equipe atende dúvidas de pagamento, acesso ao curso, '
         'garantia e reembolso.'),
        ('Comprei o curso e o acesso não chegou. O que eu faço?',
         'O acesso vem por e-mail da Hubla logo depois que o pagamento é confirmado. Procure por "Hubla" na sua caixa de entrada, no spam e na aba '
         f'Promoções. No PIX e no cartão a confirmação costuma ser rápida. Se não encontrar, mande uma mensagem no WhatsApp do suporte, <a href="{wa}">{vis}</a>, com o e-mail usado na compra.'),
        ('Como pedir reembolso do curso do Rian Tavares?',
         f'Dentro do prazo da garantia, peça o reembolso pelo WhatsApp do suporte, <a href="{wa}">{vis}</a>, '
         'informando o e-mail da compra. O valor volta integral.'),
        ('Até quando posso pedir o reembolso?',
         'No Sistema Multiplicador, até 7 dias depois da compra sem explicar o motivo, e até 30 dias se você usou a Assessor.IA, o treinamento e o acompanhamento e mesmo assim não conseguiu começar a investir. '
         'No Invista Para Prosperar e no Investidor em 7 Dias comprado separado, até 15 dias depois da compra.'),
        ('Quem vende os cursos do Rian Tavares?',
         'Os cursos são vendidos pela Hubla, plataforma de pagamentos e cursos online. A cobrança e o e-mail de acesso chegam em nome da Hubla.'),
        ('Recebi uma mensagem pedindo pagamento em nome do Rian. É verdade?',
         f'Na dúvida, não pague. Confirme antes no WhatsApp oficial do suporte, <a href="{wa}">{vis}</a>, ou no Instagram '
         '<a href="https://www.instagram.com/falecomrian/">@falecomrian</a>.'),
    ]
    corpo = f'''<section class="pi-hero sem-foto">
  <div class="pi-hero-in">
    <div>
      <span class="section-eyebrow" style="color: var(--terra-bright);">Atendimento</span>
      <h1>Atendimento ao aluno do Rian Tavares</h1>
      <p class="sub">Acesso que não chegou, pagamento, garantia ou reembolso. O suporte oficial atende pelo WhatsApp <strong>{vis}</strong>.</p>
      <p style="margin-top: 26px;"><a class="cta" href="{wa}">Falar com o suporte no WhatsApp</a></p>
    </div>
  </div>
</section>

<section class="section section-paper">
  <div class="pi-texto">
    <h2>Não recebi o acesso</h2>
    <p>O acesso chega por e-mail da Hubla logo depois que o pagamento é confirmado. Procure por "Hubla" na caixa de entrada, no spam e na aba Promoções. No e-mail tem o link para criar a sua senha e entrar nas aulas.</p>
    <p>Se não encontrar, mande uma mensagem no WhatsApp do suporte com o e-mail que você usou na compra.</p>

    <h2>Garantia e reembolso</h2>
    <p>O Sistema Multiplicador tem 7 dias de garantia incondicional e 30 dias de garantia condicional, para quem usou a Assessor.IA, o treinamento e o acompanhamento e não conseguiu começar a investir. O Invista Para Prosperar e o Investidor em 7 Dias comprado separado têm 15 dias de garantia incondicional.</p>
    <p>Peça o reembolso dentro do prazo pelo WhatsApp do suporte, informando o e-mail da compra. O valor volta integral.</p>

    <h2>Cuidado com golpes</h2>
    <p>Os cursos do Rian são vendidos só pelas páginas oficiais, com pagamento pela Hubla. Se alguém pedir pagamento por outro caminho em nome do Rian, confirme antes no WhatsApp oficial ou no Instagram <a href="https://www.instagram.com/falecomrian/">@falecomrian</a>.</p>
  </div>
</section>

<section class="section section-paper-warm">
  <div class="pi-texto pi-centro"><h2>Perguntas frequentes</h2></div>
  {faq_html(faq)}
</section>'''
    ld = [PESSOA,
          {'@type': 'ContactPage', '@id': f'{LP}/atendimento/', 'url': f'{LP}/atendimento/', 'name': 'Atendimento ao aluno do Rian Tavares',
           'inLanguage': 'pt-BR', 'dateModified': '2026-12-26',
           'mainEntity': {'@type': 'Organization', 'name': 'Rian Tavares', 'url': f'{LP}/quem-e-rian-tavares/', 'founder': {'@id': PESSOA_ID},
                          'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer support', 'telephone': '+' + num,
                                           'availableLanguage': 'Portuguese', 'url': wa}}},
          faq_ld(faq), breadcrumb('atendimento', 'Atendimento')]
    pagina('atendimento', 'Atendimento Rian Tavares | Suporte, acesso, garantia e reembolso',
           f'Fale com o suporte oficial do Rian Tavares pelo WhatsApp {vis}. Acesso que não chegou, pagamento pela Hubla, garantia e como pedir reembolso.',
           ld, corpo)


def multiplicador():
    # Fatos tirados da /i7d/ (oferta do Sistema Multiplicador, 26/12/2026) e da VSL do perpétuo. Sem data do workshop (não achada).
    pasta = 'sistema-multiplicador-rian-tavares'
    faq = [
        ('O que é o Sistema Multiplicador do Rian Tavares?',
         'É o programa do Rian Tavares para quem guarda dinheiro na poupança, na caixinha ou na conta e quer começar a investir. Ele junta 3 partes, a '
         'Assessor.IA, o Treinamento Investidor em 7 Dias e o acompanhamento ao vivo com o Rian toda semana. A inscrição é pela '
         '<a href="/i7d/">página oficial do Sistema Multiplicador</a>.'),
        ('O Sistema Multiplicador vale a pena?',
         'Vale para quem guarda dinheiro todo mês, nunca investiu ou já investe sem saber se está no lugar certo, e quer alguém junto na hora de decidir. '
         'Quem quer estudar investimentos a fundo, com renda variável e investimento no exterior em 35 aulas, encontra isso no Invista Para Prosperar. '
         'Como tem 7 dias de garantia incondicional, dá para entrar, usar a Assessor.IA, assistir às aulas e pedir o dinheiro de volta se não for para você.'),
        ('O Sistema Multiplicador é confiável?',
         'O programa é do Rian Tavares, economista e planejador financeiro certificado (CFP), com mais de 14 anos de mercado financeiro, ex-sócio de uma das '
         'maiores instituições financeiras do país e autor de 2 livros. O pagamento é feito pela Hubla, que manda o acesso por e-mail, e a compra tem '
         'garantia de 7 dias incondicional e de 30 dias condicional. O seu dinheiro nunca passa pelo Rian, fica na sua conta, no seu nome.'),
        ('Quanto custa o Sistema Multiplicador?',
         'Na página oficial, em dezembro de 2026, custa R$ 289 à vista ou 12x de R$ 29,37. É pagamento único, com acesso vitalício, sem mensalidade e sem renovação.'),
        ('O que é a Assessor.IA do Rian Tavares?',
         'É a inteligência artificial do Sistema Multiplicador. Você responde 9 perguntas, as mesmas que o Rian fazia para os clientes dele, como quanto guarda '
         'por mês, qual é o seu objetivo e como se sentiria se o dinheiro caísse 20%, e ela monta um plano a partir das suas respostas. Ela tira dúvidas '
         '24 horas por dia, explica as notícias e analisa a sugestão do gerente antes de você aplicar. Não ganha comissão de banco nem de corretora.'),
        ('A Assessor.IA escolhe os investimentos por mim?',
         'Ela monta um plano educativo com base no seu objetivo, no seu prazo e em quanto você guarda, e explica cada passo. Quem decide e faz cada operação '
         'é você, na sua conta. É educação financeira, não recomendação de investimento personalizada.'),
        ('O que aconteceu com o curso Investidor em 7 Dias?',
         'Hoje o Treinamento Investidor em 7 Dias vem dentro do Sistema Multiplicador, junto com a Assessor.IA e o acompanhamento ao vivo, e é por ele que '
         'se entra. Quem comprou o Investidor em 7 Dias separado continua com o acesso, e a garantia dessa compra é de 15 dias.'),
        ('Qual a diferença entre o Sistema Multiplicador e o Investidor em 7 Dias?',
         'O Investidor em 7 Dias é o treinamento, o passo a passo na tela, do zero. O Sistema Multiplicador inclui esse treinamento e soma a Assessor.IA, '
         'que monta o seu plano e tira dúvidas a qualquer hora, o acompanhamento ao vivo toda semana e os presentes da oferta.'),
        ('Como funciona a garantia do Sistema Multiplicador?',
         'São duas. Nos primeiros 7 dias você pede o reembolso sem precisar explicar o motivo. Até 30 dias, se você usou a Assessor.IA, o treinamento e o '
         'acompanhamento e mesmo assim não conseguiu começar a investir, o valor também volta integral. '
         f'{"O passo a passo está na " + link_atendimento() + "." if WHATS_SUPORTE else ""}'),
        ('O meu dinheiro fica com o Rian?',
         'Não. O seu dinheiro não passa pelo Rian nem pelo Sistema. Ele fica na sua conta, no seu nome, e quando você investe sai direto da sua conta para o investimento.'),
        ('Preciso ter muito dinheiro para começar?',
         'Não. O Sistema foi pensado para quem guarda R$ 200, R$ 300 ou R$ 500 por mês. O plano parte de quanto você consegue guardar.'),
        ('Preciso estudar muito? Trabalho o dia todo.',
         'Não. As aulas são curtas e você faz no seu ritmo, porque o acesso é vitalício. Os 7 dias do nome são uma sugestão de ritmo.'),
        ('Como eu recebo o acesso?',
         'Assim que o pagamento é confirmado, no cartão ou no Pix, a Hubla manda um e-mail com o login. Se não chegar em poucos minutos, olhe o spam e a aba '
         f'Promoções e, se ainda assim não encontrar, fale com o suporte{" na " + link_atendimento() if WHATS_SUPORTE else ""}.'),
    ]
    corpo = f'''<section class="pi-hero sem-foto">
  <div class="pi-hero-in">
    <div>
      <span class="section-eyebrow" style="color: var(--terra-bright);">Sistema Multiplicador</span>
      <h1>Sistema Multiplicador, o programa do Rian Tavares para quem guarda dinheiro e quer começar a investir</h1>
      <p class="sub">Junta a <strong>Assessor.IA</strong>, o <strong>Treinamento Investidor em 7 Dias</strong> e o <strong>acompanhamento ao vivo toda semana</strong> com o Rian. Pagamento único de R$ 289 ou 12x de R$ 29,37, com acesso vitalício e garantia de 7 e 30 dias.</p>
      <div class="pi-links"><a href="/i7d/" style="color: var(--terra-bright);">Ver a página oficial do Sistema Multiplicador</a></div>
    </div>
  </div>
</section>

<section class="section section-paper">
  <div class="pi-texto">
    <h2>O que é o Sistema Multiplicador</h2>
    <p>O Sistema Multiplicador é o programa de educação financeira do <a href="/quem-e-rian-tavares/">Rian Tavares</a> para quem tem dinheiro parado na poupança, na caixinha do banco digital ou na conta e quer aprender a investir, começando do zero.</p>
    <p>O nome vem do que o Rian chama de Efeito Multiplicador, o dinheiro que rende passando a render também, mês após mês. Os investimentos que ele ensina ficam no aplicativo do banco ou da corretora que você já usa. O plano parte do seu objetivo, do seu prazo e de quanto você consegue guardar.</p>

    <h2>As 3 partes do Sistema</h2>
    <h3>1. Assessor.IA</h3>
    <p>A inteligência artificial do Rian. Você responde 9 perguntas, as mesmas que ele fazia para os clientes, e ela monta um plano com base no seu objetivo, no seu prazo e em quanto você guarda.</p>
    <ul>
      <li>Monta uma linha do tempo ano a ano, com uma projeção de quanto falta para o seu objetivo</li>
      <li>Orienta o dinheiro que sobrou no mês, de acordo com o seu plano</li>
      <li>Analisa a sugestão do gerente antes de você aplicar</li>
      <li>Explica as notícias e o que elas mudam para o seu dinheiro</li>
      <li>Tira dúvidas 24 horas por dia, no celular, e não ganha comissão de banco nem de corretora</li>
    </ul>
    <h3>2. Treinamento Investidor em 7 Dias</h3>
    <p>O passo a passo na tela do computador do Rian, com cada botão na ordem certa. As aulas são curtas, começam do absoluto zero, mostram como sair das dívidas antes de investir, se for o seu caso, e explicam o que significa cada coisa que aparece no aplicativo. O acesso é vitalício, com as atualizações.</p>
    <h3>3. Acompanhamento ao vivo</h3>
    <p>Toda semana o Rian entra ao vivo para tirar dúvidas e ajudar no próximo passo. No resto da semana, quem atende é o suporte da equipe.</p>

    <h2>Presentes da oferta</h2>
    <p>Na página oficial, quem entra no Sistema Multiplicador ganha também:</p>
    <ul>
      <li>Imersão Efeito Multiplicador em Dólar, sobre ter parte do dinheiro em dólar sem conta no exterior</li>
      <li>Placar Multiplicador, um painel para ver a sua vida financeira numa tela só</li>
      <li>Efeito Multiplicador Eterno, sobre construir uma renda que continue com os seus filhos e netos</li>
      <li>Workshop Investindo Comigo Ao Vivo, para quem entra agora</li>
    </ul>

    <h2>Quanto custa e como funciona a garantia</h2>
    <p>Em dezembro de 2026, a página oficial mostra <strong>R$ 289 à vista ou 12x de R$ 29,37</strong>, no cartão ou no Pix, pela Hubla. É pagamento único, com acesso vitalício, sem mensalidade.</p>
    <p>A garantia é dupla. Nos primeiros 7 dias, o reembolso é incondicional. Até 30 dias, vale para quem usou a Assessor.IA, o treinamento e o acompanhamento e não conseguiu começar a investir. O passo a passo para pedir está na <a href="/atendimento/">página de atendimento</a>.</p>

    <h2>Para quem é</h2>
    <ul>
      <li>Quem guarda dinheiro todo mês e deixa na poupança, na caixinha ou na conta</li>
      <li>Quem nunca investiu e não sabe por onde começar</li>
      <li>Quem tem medo de perder o que juntou</li>
      <li>Quem já comprou curso e travou na hora de aplicar</li>
      <li>Quem já investe e quer conferir se o dinheiro está no lugar certo para o seu objetivo</li>
    </ul>
    <p>Para estudar investimentos a fundo, do zero ao avançado, o Rian tem o Invista Para Prosperar. A comparação está em <a href="/cursos-rian-tavares/">Cursos do Rian Tavares</a>.</p>

    <h2>Quem criou</h2>
    <p>O Sistema Multiplicador é do <a href="/quem-e-rian-tavares/">Rian Tavares</a>, economista e planejador financeiro certificado (CFP), com mais de 14 anos de mercado financeiro. Ele foi sócio de uma das maiores instituições financeiras do país, onde movimentava quase R$ 5 bilhões por mês, é CEO da Hedge Consultoria, professor de MBA e autor de 2 livros.</p>
    <div class="pi-links"><a href="/i7d/">Ver a página oficial do Sistema Multiplicador</a></div>
  </div>
</section>

<section class="section section-paper-warm">
  <div class="pi-texto pi-centro"><h2>Perguntas sobre o Sistema Multiplicador</h2></div>
  {faq_html(faq)}
</section>'''
    curso = {'@type': 'Course', '@id': f'{LP}/cursos-rian-tavares/#sistema-multiplicador', 'name': 'Sistema Multiplicador',
             'description': 'Programa de educação financeira do Rian Tavares para quem guarda dinheiro e quer começar a investir. Reúne a Assessor.IA, o Treinamento Investidor em 7 Dias e acompanhamento ao vivo toda semana.',
             'url': f'{LP}/i7d/', 'inLanguage': 'pt-BR', 'provider': {'@id': PESSOA_ID},
             'hasPart': [{'@type': 'Course', 'name': 'Treinamento Investidor em 7 Dias', 'description': 'Passo a passo na tela para começar a investir do zero.', 'provider': {'@id': PESSOA_ID}}],
             'offers': {'@type': 'Offer', 'price': '289.00', 'priceCurrency': 'BRL', 'category': 'Paid', 'url': f'{LP}/i7d/'},
             'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'Online', 'instructor': {'@id': PESSOA_ID}}}
    ld = [PESSOA, curso,
          {'@type': 'WebPage', '@id': f'{LP}/{pasta}/', 'url': f'{LP}/{pasta}/', 'name': 'Sistema Multiplicador do Rian Tavares',
           'inLanguage': 'pt-BR', 'dateModified': '2026-12-26', 'about': {'@id': curso['@id']}, 'author': {'@id': PESSOA_ID}},
          faq_ld(faq), breadcrumb(pasta, 'Sistema Multiplicador')]
    pagina(pasta, 'Sistema Multiplicador do Rian Tavares | O que é, quanto custa e garantia',
           'O Sistema Multiplicador do Rian Tavares reúne a Assessor.IA, o Treinamento Investidor em 7 Dias e acompanhamento ao vivo toda semana. '
           'O que tem, quanto custa, a garantia de 7 e 30 dias e para quem é.',
           ld, corpo)


if __name__ == '__main__':
    quem_e()
    cursos()
    if 'atendimento' in sys.argv:
        atendimento()
    multiplicador()

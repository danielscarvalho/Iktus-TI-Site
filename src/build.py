#!/usr/bin/env python3
"""Monta o site da Iktus: src/paginas/*.html + cabeçalho e rodapé -> raiz do repositório.

Uso: python3 src/build.py   (só biblioteca padrão)
"""
import json, re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.iktusti.com.br"
WHATSAPP = "5511932787401"
EMAIL = "contato@datacriticalti.com.br"

# arquivo, rótulo do menu, nome completo (rodapé e mensagem do WhatsApp)
NAV = [
    ("bia.html", "BIA", "BIA: Análise de Impacto nos Negócios"),
    ("drp.html", "DRP", "DRP: Plano de Recuperação de Desastres"),
    ("catalogo-servicos.html", "Catálogo", "Catálogo de Serviços de TI"),
    ("noc.html", "NOC", "NOC 24x7: TI e Facilities"),
    ("integracao-ia.html", "IA", "Integração Inteligente com IA e APIs"),
    ("lgpd.html", "LGPD", "LGPD Compliance e DPO as a Service"),
    ("backup.html", "Backup", "Backup e Data Recovery"),
    ("cloud.html", "Cloud", "Cloud Computing e FinOps"),
    ("seguranca-informacao.html", "Segurança", "Segurança da Informação (ISO 27001/27002)"),
]
# textos legais: páginas simples em legal/, com link no rodapé
LEGAL = [
    ("politica-privacidade.html", "Política de Privacidade"),
    ("termos-uso.html", "Termos de Uso"),
    ("cookies.html", "Cookies"),
]
MIV = "docs/iktusTI-MIV-Plataforma-de-Marca.pdf"
# tag do Google (Tag Manager + Analytics): primeira coisa do <head> em todas as páginas
GOOGLE_TAG = (ROOT / "src/google-tag.html").read_text(encoding="utf-8").strip()
NOMES = {f: n for f, _, n in NAV}


def whatsapp(pagina):
    sobre = f"o serviço de {NOMES[pagina]}" if pagina in NOMES else "os serviços"
    return f"https://wa.me/{WHATSAPP}?text=" + quote(f"Olá! Gostaria de saber mais sobre {sobre} da Iktus.", safe="")


def nova_aba(html):
    """Avisa leitores de tela que o link abre em nova aba."""
    return re.sub(r'(<a\b[^>]*target="_blank"[^>]*>)(.*?)</a>',
                  r'\1\2<span class="visually-hidden"> (abre em nova aba)</span></a>', html, flags=re.S)


def pagina(arq):
    nome, corpo = arq.name, arq.read_text(encoding="utf-8")
    titulo = re.search(r"<!-- titulo: (.*?) -->", corpo).group(1)
    desc = re.search(r"<!-- descricao: (.*?) -->", corpo).group(1)
    corpo = re.sub(r"<!-- (?:titulo|descricao): .*? -->\n", "", corpo).strip()
    wa = whatsapp(nome)
    corpo = corpo.replace("{{WA}}", wa)
    home, erro = nome == "index.html", nome == "404.html"
    b = "/" if erro else ""  # a página 404 é servida em qualquer caminho
    url = SITE + ("/" if home else f"/{nome}")
    tit = f"Iktus | {titulo}" if home else f"{titulo} | Iktus"
    atual = lambda f: ' active" aria-current="page' if f == nome else ""
    menu = "".join(f'\n     <li class="nav-item"><a class="nav-link{atual(f)}" href="{b}{f}">{r}</a></li>' for f, r, _ in NAV)
    rodape = "".join(f'\n   <li><a href="{b}{f}">{n}</a></li>' for f, _, n in NAV)
    legal = "".join(f'<a href="{b}legal/{f}">{n}</a>' for f, n in LEGAL)
    legal += f'<a href="{b}{MIV}" target="_blank" rel="noopener" type="application/pdf">Manual da Marca (PDF)</a>'
    org = {"@type": "Organization", "name": "Iktus", "url": SITE + "/", "logo": SITE + "/assets/img/logo-iktus.png",
           "parentOrganization": {"@type": "Organization", "name": "DatacriticalTI", "url": "https://www.datacriticalti.com.br/"}}
    ld = {"@context": "https://schema.org", **org} if home else {
        "@context": "https://schema.org", "@type": "Service", "name": NOMES.get(nome, titulo), "description": desc,
        "url": url, "areaServed": "BR", "provider": org}
    seo = '<meta name="robots" content="noindex">' if erro else f'''<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Iktus">
<meta property="og:title" content="{tit}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-iktus.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
{GOOGLE_TAG}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{tit}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#344D8B">
{seo}
<link rel="icon" href="{b}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{b}assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="{b}assets/css/bootstrap.min.css">
<link rel="stylesheet" href="{b}assets/css/iktus.css">
</head>
<body>
<a class="visually-hidden-focusable position-absolute top-0 start-0 m-2 btn btn-dc" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header">
 <div class="topbar bg-white border-bottom">
  <div class="container d-flex align-items-center gap-4 py-3">
   <a class="logo" href="{b or './'}" aria-label="Iktus TI, página inicial"><img src="{b}assets/img/logo-iktus.svg" alt="Iktus TI" width="150" height="64"></a>
   <ul role="list" class="list-unstyled d-none d-lg-flex gap-4 ms-auto mb-0 small lh-sm">
    <li><small><b>Emergências</b> <a href="tel:+551150215252">(11) 5021-5252</a></small></li>
    <li><small><b>Atendimento</b> 08:00 às 20:00 (seg. a sex.)</small></li>
    <li><small><b>Localização</b> São Paulo, SP</small></li>
   </ul>
   <a class="btn btn-dc d-none d-md-inline-block ms-auto ms-lg-0" href="{wa}" target="_blank" rel="noopener">Solicite um orçamento</a>
  </div>
 </div>
 <nav class="navbar navbar-expand-xl navbar-dark navbar-dc py-0" aria-label="Navegação principal">
  <div class="container">
   <span class="navbar-brand d-xl-none py-2 small text-uppercase fw-semibold">Menu</span>
   <button class="navbar-toggler my-2" type="button" data-bs-toggle="collapse" data-bs-target="#menu" aria-controls="menu" aria-expanded="false" aria-label="Abrir menu"><span class="navbar-toggler-icon"></span></button>
   <div class="collapse navbar-collapse" id="menu">
    <ul class="navbar-nav">
     <li class="nav-item"><a class="nav-link{atual("index.html")}" href="{b or './'}">Home</a></li>{menu}
     <li class="nav-item"><a class="nav-link" href="{"/" if erro else ""}#contato">Contato</a></li>
    </ul>
   </div>
  </div>
 </nav>
</header>
<main id="conteudo" tabindex="-1">
{corpo}
</main>
<footer class="site-footer bg-white">
 <div class="container py-5"><div class="row g-4">
  <div class="col-md-6 col-lg-5"><img src="{b}assets/img/logo-iktus.svg" alt="Iktus TI" width="170" height="73" class="logo-f d-block mb-3">
   <p class="group-line mb-2">Iktus é uma empresa <a href="https://www.datacriticalti.com.br/" target="_blank" rel="noopener">DatacriticalTI</a></p>
   <p class="mb-0">Consultoria e serviços de TI para ambientes de missão crítica: continuidade, governança, segurança, nuvem e integração.</p></div>
  <div class="col-md-6 col-lg-4"><h2>Contato</h2>
   <address><p class="mb-1">Av. Eng. Armando de Arruda Pereira, 2937, Bloco C, Sala 523<br>Jabaquara, São Paulo, SP · CEP 04309-011</p>
   <p class="mb-1"><a href="tel:+551150215252">(11) 5021-5252</a> · <a href="{wa}" target="_blank" rel="noopener">WhatsApp (11) 93278-7401</a></p><p class="mb-0"><a href="mailto:{EMAIL}">{EMAIL}</a></p></address></div>
  <nav class="col-lg-3" aria-label="Serviços no rodapé"><h2>Serviços</h2><ul role="list">{rodape}</ul></nav>
 </div></div>
 <div class="copy"><div class="container py-3 d-flex flex-wrap justify-content-between gap-2"><span>© 2026 Iktus · Soluções tecnológicas para ambientes de missão crítica</span><nav class="legal-links" aria-label="Textos legais e marca">{legal}</nav></div></div>
</footer>
<script src="{b}assets/js/bootstrap.bundle.min.js" defer></script>
</body>
</html>
'''


def pagina_legal(arq):
    corpo = arq.read_text(encoding="utf-8")
    titulo = re.search(r"<!-- titulo: (.*?) -->", corpo).group(1)
    desc = re.search(r"<!-- descricao: (.*?) -->", corpo).group(1)
    corpo = re.sub(r"<!-- (?:titulo|descricao): .*? -->\n", "", corpo).strip()
    corpo = corpo.replace("{{PROVEDORES}}", (arq.parent / "_provedores.html").read_text(encoding="utf-8").strip())
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
{GOOGLE_TAG}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} | Iktus</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/legal/{arq.name}">
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/css/bootstrap.min.css">
<link rel="stylesheet" href="../assets/css/iktus.css">
</head>
<body>
<div class="legal">
<header><a class="logo" href="../" aria-label="Iktus TI, página inicial"><img src="../assets/img/logo-iktus.svg" alt="Iktus TI" width="150" height="64"></a></header>
<main>
{corpo}
</main>
</div>
</body>
</html>
'''


def main():
    urls = []
    for arq in sorted((ROOT / "src/paginas").glob("*.html")):
        (ROOT / arq.name).write_text(nova_aba(pagina(arq)), encoding="utf-8")
        if arq.name != "404.html":
            urls.append(SITE + ("/" if arq.name == "index.html" else f"/{arq.name}"))
        print("ok", arq.name)
    (ROOT / "legal").mkdir(exist_ok=True)
    for f, _ in LEGAL:
        (ROOT / "legal" / f).write_text(pagina_legal(ROOT / "src/legal" / f), encoding="utf-8")
        urls.append(f"{SITE}/legal/{f}")
        print("ok legal/" + f)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f" <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /src/\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    main()

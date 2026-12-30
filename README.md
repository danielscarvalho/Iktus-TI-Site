# Site da Iktus

Site estático da **Iktus**, uma empresa DatacriticalTI: https://www.iktusti.com.br

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `src/paginas/` | Conteúdo de cada página (edite aqui) |
| `src/legal/` | Política de Privacidade, Termos de Uso e Cookies (gerados em `legal/`) |
| `docs/iktusTI-MIV-Plataforma-de-Marca.pdf` | Manual de Identidade Visual, com link no rodapé (para atualizar, substitua com o mesmo nome) |
| `src/google-tag.html` | Tag do Google (GTM-TCC2PR9H), inserida logo após `<head>` em todas as páginas |
| `src/build.py` | Menu, cabeçalho, rodapé, contatos e SEO; gera as páginas da raiz |
| `*.html`, `sitemap.xml`, `robots.txt` | Arquivos gerados, servidos pelo GitHub Pages |
| `assets/css/iktus.css` | Cores, tipografia e componentes |
| `assets/img/logo-iktus.svg` | Logo (cabeçalho e rodapé) |
| `CNAME` | Domínio do GitHub Pages |

## Editar e testar

```bash
python3 src/build.py          # usa só a biblioteca padrão
python3 -m http.server 8000   # http://localhost:8000
```

## Publicar

1. **Settings > Pages**: Source `Deploy from a branch`, branch `main`, pasta `/ (root)`.
2. No DNS de `iktusti.com.br`:
   - `www` · CNAME · `danielscarvalho.github.io`
   - domínio raiz · A · `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
3. De volta em **Settings > Pages**, marque **Enforce HTTPS** quando o certificado for emitido.

## Marca

Azul `#344D8B` · Verde `#00A20E` · Laranja `#FB6701` · Fonte Poppins (hospedada no site, licença OFL).
Ao receber o MIV, substitua `assets/img/logo-iktus.svg` pelo arquivo oficial com o mesmo nome.

Bootstrap 5.3.3 (licença MIT).

## Acessibilidade (meta: WCAG 2.2 AA)

- Texto laranja pequeno usa `--dc-orange-t` (`#B84A00`); sobre fundo laranja `#FB6701`, o texto é azul-escuro (`#1B2A52`).
- Diagramas `<svg role="img">`: o `aria-label` precisa descrever o conteúdo do desenho. Ícones decorativos usam `aria-hidden="true"`.
- Tabelas têm `<caption>` e `scope`; áreas com rolagem têm `tabindex="0"`, `role="region"` e `aria-label`.
- O `build.py` acrescenta o aviso "(abre em nova aba)" aos links com `target="_blank"`.

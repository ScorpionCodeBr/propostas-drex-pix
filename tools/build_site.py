#!/usr/bin/env python3
"""Build the static trilingual site from the Markdown documents in docs/.

Output layout (GitHub Pages, served from repository root):
  index.html        -> redirect to pt/
  pt/index.html     -> full document in Portuguese
  en/index.html     -> full document in English
  es/index.html     -> full document in Spanish
  assets/style.css  -> shared stylesheet
"""
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent

LANGS = {
    "pt": {
        "file": "docs/propostas.pt-BR.md",
        "lang_attr": "pt-BR",
        "label": "Português",
        "title": "Infraestrutura Financeira Programável — Propostas para o Debate Público",
        "hero": (
            "Estas ideias foram originalmente enviadas como propostas ao piloto do Drex, "
            "a plataforma de moeda digital do Banco Central do Brasil, e são agora publicadas "
            "para debate público. <strong>Qualquer país, governo, banco central, órgão público "
            "ou regulador, instituição ou empresa pode aplicá-las e implementá-las</strong> — no todo "
            "ou em parte, no que couber à sua competência e ao seu ordenamento jurídico — "
            "adaptando-as à sua realidade, sem necessidade de autorização."
        ),
        "nav_title": "Capítulos",
        "footer": (
            "Texto para debate público. Qualquer país, governo, banco central, órgão público ou "
            "regulador, instituição ou empresa pode aplicar e implementar estas ideias, no que "
            "couber, sem necessidade de autorização. Reprodução livre com indicação desta fonte."
        ),
        "doc_link": "Documento em Markdown",
    },
    "en": {
        "file": "docs/propostas.en.md",
        "lang_attr": "en",
        "label": "English",
        "title": "Programmable Financial Infrastructure — Proposals for Public Debate",
        "hero": (
            "These ideas were originally submitted as proposals to the pilot of Drex, the "
            "digital currency platform of the Central Bank of Brazil, and are now published "
            "for public debate. <strong>Any country, government, central bank, public body or "
            "regulator, institution or company may apply and implement them</strong> — in whole "
            "or in part, as applicable to its own competence and legal order — adapting them to "
            "its own reality, without needing anyone's authorization."
        ),
        "nav_title": "Chapters",
        "footer": (
            "A text for public debate. Any country, government, central bank, public body or "
            "regulator, institution or company may apply and implement these ideas, as "
            "applicable, without needing anyone's authorization. Free reproduction with "
            "attribution to this source."
        ),
        "doc_link": "Document in Markdown",
    },
    "es": {
        "file": "docs/propostas.es.md",
        "lang_attr": "es",
        "label": "Español",
        "title": "Infraestructura Financiera Programable — Propuestas para el Debate Público",
        "hero": (
            "Estas ideas fueron enviadas originalmente como propuestas al piloto del Drex, la "
            "plataforma de moneda digital del Banco Central de Brasil, y ahora se publican para "
            "el debate público. <strong>Cualquier país, gobierno, banco central, órgano público o "
            "regulador, institución o empresa puede aplicarlas e implementarlas</strong> — en todo "
            "o en parte, en lo que corresponda a su competencia y a su ordenamiento jurídico — "
            "adaptándolas a su realidad, sin necesidad de autorización."
        ),
        "nav_title": "Capítulos",
        "footer": (
            "Texto para el debate público. Cualquier país, gobierno, banco central, órgano "
            "público o regulador, institución o empresa puede aplicar e implementar estas ideas, "
            "en lo que corresponda, sin necesidad de autorización. Reproducción libre con "
            "indicación de esta fuente."
        ),
        "doc_link": "Documento en Markdown",
    },
}

TEMPLATE = """<!DOCTYPE html>
<html lang="{lang_attr}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{title}">
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <div class="brand"><span class="brand-rule"></span>{brand}</div>
    <nav class="lang-switch" aria-label="Language">
{lang_links}
    </nav>
  </div>
</header>
<section class="hero">
  <div class="hero-inner">
    <h1>{title}</h1>
    <p class="hero-note">{hero}</p>
    <p class="hero-doc"><a href="../{doc_file}">{doc_link}</a></p>
  </div>
</section>
<div class="layout">
  <aside class="sidebar">
    <h2>{nav_title}</h2>
    <ol>
{nav_items}
    </ol>
  </aside>
  <main class="content">
{body}
  </main>
</div>
<footer class="site-footer">
  <div class="footer-inner">
    <p>{footer}</p>
  </div>
</footer>
</body>
</html>
"""


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9à-ÿ\s-]", "", text)
    text = re.sub(r"[\s]+", "-", text.strip())
    return text or "secao"


def build_lang(code: str, cfg: dict) -> None:
    src = ROOT / cfg["file"]
    md_text = src.read_text(encoding="utf-8")

    headings = []  # (level, text)
    for line in md_text.splitlines():
        m = re.match(r"^(#{1,2})\s+(.*)$", line)
        if m:
            headings.append((len(m.group(1)), m.group(2).strip()))

    html_body = markdown.markdown(
        md_text,
        extensions=["toc", "sane_lists"],
        extension_configs={"toc": {"toc_depth": 2}},
    )

    # Build nav from h2 headings, linking to the ids generated by the toc extension.
    id_matches = re.findall(r'<h2 id="([^"]+)">', html_body)
    h2_texts = [t for lvl, t in headings if lvl == 2]
    nav_items = "\n".join(
        f'      <li><a href="#{hid}">{text}</a></li>'
        for hid, text in zip(id_matches, h2_texts)
    )

    lang_links = "\n".join(
        f'      <a href="../{c}/"{" class=\"active\"" if c == code else ""}>{L["label"]}</a>'
        for c, L in LANGS.items()
    )

    page = TEMPLATE.format(
        lang_attr=cfg["lang_attr"],
        title=cfg["title"],
        brand="Drex &middot; Pix &middot; CBDC",
        hero=cfg["hero"],
        doc_file=cfg["file"],
        doc_link=cfg["doc_link"],
        nav_title=cfg["nav_title"],
        nav_items=nav_items,
        body=html_body,
        lang_links=lang_links,
        footer=cfg["footer"],
    )
    out_dir = ROOT / code
    out_dir.mkdir(exist_ok=True)
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    print(f"built {code}/index.html ({len(page)} bytes, {len(h2_texts)} sections)")


def main() -> None:
    for code, cfg in LANGS.items():
        build_lang(code, cfg)
    (ROOT / "index.html").write_text(
        """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Infraestrutura Financeira Programável — Propostas para o Debate Público</title>
<meta http-equiv="refresh" content="0; url=pt/">
<link rel="canonical" href="pt/">
</head>
<body>
<p><a href="pt/">Português</a> &middot; <a href="en/">English</a> &middot; <a href="es/">Español</a></p>
</body>
</html>
""",
        encoding="utf-8",
    )
    print("built index.html redirect")


if __name__ == "__main__":
    main()

"""Exporte une page HTML en PDF A4 avec Chromium (Playwright).

Remplace render.py, render_fc.py, render_flow.py, render_rt.py et render_so.py.

Deux modes, choisis automatiquement :
- « pages » : le document contient des blocs .page de taille fixe (plaquette).
  Le PDF suit la taille @page du CSS, et le script signale les pages dont
  le contenu déborde.
- « flux » : document long sans .page (manuel, guide). Marges de 16 mm et
  pied de page « Robin Borreil · <titre> · <mention> », numéro de page.

Usage :
  python3 render.py source.html sortie.pdf [--mode pages|flux]
                    [--titre "Manuel d'intervention"] [--mention "document interne"]
                    [--auteur "Robin Borreil"]
Sans --titre, le <title> du HTML est utilisé. --mention "" retire la mention.
"""
import argparse
import html
import pathlib
import sys

from playwright.sync_api import sync_playwright

FOOT = (
    '<div style="width:100%;font-size:8px;color:#55555F;padding:0 16mm;display:flex;'
    'justify-content:space-between;font-family:sans-serif"><span>{gauche}</span>'
    '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
)

OVERFLOW_JS = """[...document.querySelectorAll('.page')].map((p,i)=>{
  const r=p.getBoundingClientRect(); let m=0;
  p.querySelectorAll('*').forEach(e=>{const b=e.getBoundingClientRect(); if(b.height>0) m=Math.max(m,b.bottom-r.top)});
  return [i+1, Math.round(r.height), Math.round(m)]})"""


def lancer_navigateur(p):
    """Chromium de Playwright, sinon Google Chrome installé sur la machine."""
    try:
        return p.chromium.launch()
    except Exception as e:
        try:
            return p.chromium.launch(channel="chrome")
        except Exception:
            sys.exit(f"Aucun navigateur disponible ({e.__class__.__name__}). "
                     "Lancer : pip install playwright && playwright install chromium")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("pdf")
    ap.add_argument("--mode", choices=["auto", "pages", "flux"], default="auto")
    ap.add_argument("--titre")
    ap.add_argument("--mention", default="document interne")
    ap.add_argument("--auteur", default="Robin Borreil")
    a = ap.parse_args()

    src = pathlib.Path(a.source).resolve()
    if not src.is_file():
        sys.exit(f"Fichier introuvable : {src}")
    out = pathlib.Path(a.pdf).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        b = lancer_navigateur(p)
        pg = b.new_page(viewport={"width": 900, "height": 1200})
        pg.goto(src.as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")

        mode = a.mode
        if mode == "auto":
            mode = "pages" if pg.evaluate("document.querySelectorAll('.page').length") else "flux"

        fonts = pg.evaluate("[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family+' '+f.weight)")
        print("mode :", mode)
        print("polices chargées :", ", ".join(sorted(set(fonts))) or "aucune (vérifier fonts/)")

        problemes = []
        if mode == "pages":
            for n, h, m in pg.evaluate(OVERFLOW_JS):
                if m > h + 1:
                    problemes.append(f"page {n} : contenu {m}px pour {h}px disponibles")

        pg.emulate_media(media="print")
        if mode == "pages":
            pg.pdf(path=str(out), format="A4", print_background=True, prefer_css_page_size=True)
        else:
            titre = a.titre or pg.title() or src.stem
            parts = [a.auteur, titre] + ([a.mention] if a.mention else [])
            gauche = html.escape(" · ".join(p for p in parts if p))
            pg.pdf(
                path=str(out), format="A4", print_background=True,
                display_header_footer=True, header_template="<div></div>",
                footer_template=FOOT.format(gauche=gauche),
                margin={"top": "16mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
            )
        b.close()

    print("PDF :", out)
    if problemes:
        print("DÉBORDEMENTS :")
        for pb in problemes:
            print(" -", pb)
        sys.exit(2)


if __name__ == "__main__":
    main()

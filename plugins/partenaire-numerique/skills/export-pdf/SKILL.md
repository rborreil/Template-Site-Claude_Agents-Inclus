---
name: export-pdf
description: Exporte un document HTML imprimable (plaquette, manuel, guide, proposition) en PDF A4 avec Chromium, puis vérifie polices, nombre de pages et débordements. Utiliser quand on demande de générer, régénérer ou mettre à jour un PDF client ou interne.
argument-hint: "[source.html] [sortie.pdf]"
allowed-tools: Read, Grep, Glob, Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/render.py *), Bash(pdfinfo *), Bash(pdftotext *)
---

# Skill : Export PDF

Un seul script pour tous les documents imprimables. Il remplace `render.py`, `render_fc.py`, `render_flow.py`, `render_rt.py` et `render_so.py`, qui ne différaient que par le texte du pied de page.

Arguments reçus : `$ARGUMENTS`

## 1. Identifier la source et la sortie

- Source : un fichier `.html` (dans l'écosystème commercial : `03-commercial/print-sources/`).
- Sortie : toujours dans `exports/` à la racine du dépôt, même nom que la source, extension `.pdf`.
- Si aucun argument n'est donné, lister les `.html` de `print-sources/` avec la date de modification de leur PDF, et proposer ceux dont la source est plus récente que le PDF.

## 2. Avant d'exporter

- Si la source est générée (par exemple `strategie-offres.html` par `build_so.py` depuis les fichiers Markdown), relancer d'abord le générateur depuis son dossier.
- Document commercial (plaquette, proposition, tarifs) : relire les prix contre `03-commercial/offers/catalogue-interne.md` et `abonnements.md`. Chaque prix doit être HT, avec la mention « TVA non applicable, art. 293 B du CGI ».
- Aucun faux témoignage, chiffre, client ou résultat. Une démonstration fictive est signalée comme telle.

## 3. Exporter

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/render.py SOURCE.html SORTIE.pdf [--titre "Titre du pied de page"] [--mention "document interne"]
```

Le mode est choisi automatiquement :

| Mode | Quand | Rendu |
| --- | --- | --- |
| `pages` | La source contient des blocs `.page` (plaquette) | Taille `@page` du CSS, pas de pied de page ajouté, alerte si une page déborde |
| `flux` | Document long sans `.page` (manuel, guide, recettes) | Marges 16 mm, pied « Robin Borreil · Titre · document interne » et « n / total » |

- `--titre` : sinon le `<title>` du HTML est utilisé.
- `--mention ""` : pour un document client, retirer « document interne ».
- `--mode pages|flux` : forcer le mode.

Prérequis, une fois : `pip install playwright && playwright install chromium`. Sans Chromium de Playwright, le script essaie Google Chrome installé.

## 4. Vérifier

- Code de sortie `2` : au moins une page déborde. Raccourcir le texte ou ajuster la mise en page, puis relancer. Ne jamais livrer un PDF qui déborde.
- La ligne « polices chargées » doit lister les polices de la charte (Unbounded et Onest pour la direction F). Sinon, vérifier le dossier `fonts/` et les `@font-face`.
- `pdfinfo SORTIE.pdf` : nombre de pages cohérent avec l'attendu (le tableau du `README.md` de `print-sources/`). Mettre à jour ce tableau si le nombre change.
- `pdftotext -l 1 SORTIE.pdf -` : la première page contient le bon titre et la bonne date.

## 5. Rendre compte

```
## Export PDF
- Source : ...
- PDF : exports/... (N pages, mode pages|flux)
- Vérifications : polices OK, aucun débordement, prix relus
- À faire : ...
```

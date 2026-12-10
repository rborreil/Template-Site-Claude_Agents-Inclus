# CLAUDE.md — Projet Site Vitrine TPE/PME

## Contexte

Template de site vitrine professionnel pour TPE/PME.
Concu pour etre duplique rapidement pour chaque nouveau client.
Stack : HTML, CSS, JS vanilla — zero framework.

## Structure du projet

```
public/index.html     -> Page principale (ouvrir directement dans le navigateur)
src/css/variables.css -> Tokens de design (couleurs, typo, spacing)
src/css/reset.css     -> Reset CSS leger
src/css/layout.css    -> Grilles, conteneurs, header, footer
src/css/components.css-> Composants UI (hero, cards, form, boutons)
src/css/utilities.css -> Classes utilitaires
src/js/main.js        -> JS (menu mobile, validation formulaire)
src/img/              -> Images du projet
```

## Conventions de developpement

### Nommage CSS
- Methode BEM : `.block__element--modifier`
- Prefixes par role : `.header__`, `.nav__`, `.card__`, `.form__`, `.hero__`
- Utilities en camelCase court : `.text-center`, `.mt-lg`, `.flex`

### HTML
- Semantique : `<header>`, `<main>`, `<section>`, `<footer>`, `<article>`, `<nav>`
- Attributs ARIA sur les elements interactifs
- `aria-labelledby` sur chaque section avec un `id` sur le titre

### JavaScript
- IIFE pour eviter les globales
- Pas de dependance externe
- Validation cote client = UX seulement (jamais de securite)

### Architecture CSS
- Ordre d'import : variables -> reset -> layout -> components -> utilities
- Mobile-first : styles de base = mobile, media queries = desktop
- Breakpoints : 640px (tablette), 960px (desktop)

## Systeme agents & skills

Les agents et skills vivent dans le plugin `partenaire-numerique` (`plugins/partenaire-numerique/`), publie par le marketplace `rborreil-plugins` de ce depot. `.claude/settings.json` l'active pour ce projet ; pour l'avoir dans tous les projets, voir `plugins/partenaire-numerique/README.md`. Dans une session, leurs noms sont prefixes : agent `partenaire-numerique:ui-auditor`, skill `/partenaire-numerique:audit-ui`.

### Agents (plugins/partenaire-numerique/agents/) — Missions autonomes

| Agent               | Role                                     | Quand l'utiliser                                  | Outils / modele              |
|---------------------|------------------------------------------|---------------------------------------------------|------------------------------|
| `frontend-builder`  | Construit sections et composants         | Ajout de contenu, nouvelle page, nouveau composant | Tous / modele de la session  |
| `ui-auditor`        | Audit complet UI/UX/A11y/SEO            | Apres chaque phase de dev, avant review           | Lecture seule / sonnet       |
| `bug-hunter`        | Detecte et corrige les bugs             | Quand quelque chose ne marche pas ou audit general | Tous / modele de la session  |
| `reviewer`          | Revue de code qualite avant livraison   | Avant livraison client, apres gros changements    | Lecture seule / sonnet       |
| `deployment-checker`| Checklist pre-mise en production        | Dernier check avant deploiement                   | Lecture + Bash / haiku       |

Les agents d'audit sont en lecture seule (champ `tools` du frontmatter) : ils produisent un rapport, les corrections passent par `bug-hunter` ou `frontend-builder`.

### Skills (plugins/partenaire-numerique/skills/<nom>/SKILL.md) — Operations rapides

| Skill         | Role                          | Complement de        |
|---------------|-------------------------------|----------------------|
| `/audit-ui`   | Audit express 10 points       | `ui-auditor` (deep)  |
| `/debug-form` | Diagnostic formulaire complet | `bug-hunter`         |
| `/new-section`| Scaffolding d'une section     | `frontend-builder`   |
| `/pre-deploy` | Checklist express pre-deploy  | `deployment-checker`  |

### Skills metier (activite commerciale, dans le meme plugin)

| Skill                      | Role                                                             |
|----------------------------|------------------------------------------------------------------|
| `/prototype-client`        | Prototype de prospection : noindex, bandeau, simulations signalees, 4 docs |
| `/proposition-commerciale` | Proposition chiffree depuis le catalogue et les abonnements      |
| `/export-pdf`              | Export HTML vers PDF A4 (script unique `scripts/render.py`)      |

### Ordre de mobilisation sur un projet client

```
1. frontend-builder  → Construction du site (sections, contenu)
2. ui-auditor        → Audit qualite apres dev
3. bug-hunter        → Correction des problemes trouves
4. reviewer          �� Revue de code finale
5. deployment-checker→ Validation pre-production
```

## Personnalisation client

Pour adapter le template a un nouveau client :
1. Modifier `variables.css` (couleurs, typo)
2. Remplacer "NomClient" dans `index.html`
3. Mettre a jour meta description et title
4. Remplacer le favicon
5. Adapter le contenu des sections

## Checklist qualite

### Responsive
- [ ] Teste sur mobile (320px)
- [ ] Teste sur tablette (768px)
- [ ] Teste sur desktop (1280px+)
- [ ] Menu mobile fonctionne

### SEO
- [ ] `<title>` unique et descriptif
- [ ] `<meta description>` presente
- [ ] Balises semantiques correctes (h1 unique, h2 par section)
- [ ] `lang="fr"` sur `<html>`
- [ ] Images avec attribut `alt`

### Accessibilite
- [ ] Navigation au clavier possible
- [ ] `aria-label` sur les boutons sans texte visible
- [ ] `aria-expanded` sur le menu toggle
- [ ] Contraste suffisant (ratio 4.5:1 minimum)
- [ ] Focus visible sur elements interactifs

### Performance
- [ ] Pas de CSS/JS inutile
- [ ] Google Fonts avec `preconnect`
- [ ] Images optimisees (WebP si possible)
- [ ] CSS et JS chargeables en defer/async

### Code
- [ ] HTML valide (W3C)
- [ ] Pas de `style` inline (sauf exception documentee)
- [ ] JS sans erreur console
- [ ] Fichiers bien commentes

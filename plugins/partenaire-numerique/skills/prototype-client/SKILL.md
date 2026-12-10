---
name: prototype-client
description: Construit un prototype web de prospection pour un client potentiel (site statique multi-pages, fonctionnalités simulées et signalées, noindex, bandeau « prototype non officiel ») avec ses 4 documents d'accompagnement. Utiliser quand on prépare une maquette ou une démo de site pour une proposition commerciale.
argument-hint: "[nom du prospect] [secteur]"
---

# Skill : Prototype client

Méthode du prototype La Canaillerie (novembre 2026), rendue reproductible. Le prototype montre une direction artistique et des parcours, **pas** un site de production. C'est un outil de vente : il doit être beau, honnête et présentable en rendez-vous.

Prospect : `$ARGUMENTS`

## Règles non négociables

- **Honnêteté** : aucun faux témoignage, chiffre, capacité d'accueil, client ou logo de référence. Les références sont des emplacements « à valider ». Toute donnée inventée (plats, prix, dates, textes) est marquée « Démo », « Exemple » ou « Simulation » dans l'interface.
- **Non indexé** : `<meta name="robots" content="noindex, nofollow">` sur chaque page, `robots.txt` qui bloque tout, en-tête `X-Robots-Tag` dans `netlify.toml`.
- **Bandeau** en haut de chaque page, bouton « Prototype » flottant et fenêtre « Ce qui est simulé » (gabarit : `${CLAUDE_SKILL_DIR}/templates/bandeau-prototype.html`).
- **Aucun envoi réel** : les formulaires valident pour de vrai mais simulent l'envoi et l'affichent (« Aucun envoi effectué »).
- **Aucune information inventée présentée comme vraie** : adresse exacte, horaires, contacts sont « à confirmer » tant que le prospect ne les a pas donnés.
- Ne pas utiliser le logo, les photos ou les textes du site actuel sans le noter comme « repris du site existant, à confirmer ».

## Étapes

### 1. Analyse et plan (avant tout code)

Remplir `docs/analyse-et-plan.md` à partir de `${CLAUDE_SKILL_DIR}/templates/analyse-et-plan.md` :
- Point de départ : site existant (si consultable), fiche Google, réseaux, matériaux fournis. Noter ce qui n'a pas pu être consulté.
- Ce qui est gardé, ce qui est corrigé et pourquoi.
- Tableau « éléments authentiques à confirmer / opportunités ».
- Direction artistique nommée (palette avec contrastes AA vérifiés, 2 à 3 familles de polices, signes graphiques, mouvement).
- Plan technique.

Montrer ce plan à Rob et attendre son accord avant de coder.

### 2. Construire

Stack par défaut : HTML sémantique, CSS moderne mobile-first (tokens en tête de fichier), JavaScript vanilla en script classique, sans build. Tout doit marcher en ouvrant `index.html` en `file://`.

```
index.html, <pages>.html, 404.html
assets/css/styles.css   # une feuille, tokens en tête
assets/js/data.js       # données de démo, structurées comme les futurs champs du CMS
assets/js/main.js       # interactions, modules activés selon la présence des éléments
assets/img/favicon.svg
docs/                   # les 4 documents ci-dessous
netlify.toml, robots.txt, .nojekyll
```

- Plusieurs pages statiques plutôt qu'une SPA (URL partageables, bouton retour).
- Une page dédiée au parcours qui rapporte le plus au prospect (groupes, devis, réservation...).
- Données séparées dans `data.js`. Dates d'exemple recalculées par rapport au jour de consultation.
- Accessibilité : lien d'évitement, clavier, `dialog` natif, `aria-live`, erreurs reliées aux champs, cibles de 44 px, `prefers-reduced-motion`.
- SEO de base malgré le `noindex` (titres, descriptions, Open Graph, `lang="fr"`, JSON-LD minimal avec uniquement des données sûres) : c'est ce qui sera repris en production.
- Copier `${CLAUDE_SKILL_DIR}/templates/robots.txt` et `${CLAUDE_SKILL_DIR}/templates/netlify.toml`.

### 3. Vérifier

Si un navigateur est disponible (navigateur intégré de l'app Desktop, Chrome, ou Playwright) :
- Ouvrir chaque page en 390 px et 1440 px : aucune erreur console, aucun défilement horizontal.
- Tester les parcours clés : menu mobile, filtres, fenêtres, formulaires (erreurs, chargement, confirmation).
- Vérifier les liens internes et les ancres.

Noter dans le README ce qui n'a pas pu être vérifié (photos, site existant inaccessible...).

### 4. Documents d'accompagnement

À partir des gabarits de `${CLAUDE_SKILL_DIR}/templates/` :

| Document | Rôle |
| --- | --- |
| `docs/analyse-et-plan.md` | Choix créatifs et techniques (étape 1) |
| `docs/fonctionnalites-simulees.md` | Ce qui est simulé, ce qui fonctionne, ce qu'il faudra en production |
| `docs/contenus-a-valider.md` | Checklist à cocher avec le prospect pendant le rendez-vous |
| `docs/migration-<cms>.md` | Passage en production (WordPress + ACF, Astro...), étapes proposées |

Plus un `README.md` : aperçu des pages, structure, lancer en local, déployer (Netlify Drop ou GitHub Pages), choix techniques, vérifications effectuées.

### 5. Préparer le rendez-vous

- Déployer sur Netlify (glisser-déposer) ou GitHub Pages, et donner l'URL.
- Proposer d'enchaîner avec `/partenaire-numerique:proposition-commerciale` pour chiffrer la version de production.

## Rendu final

```
## Prototype [prospect]
- URL : ...
- Pages : ...
- Simulé : ...
- Non vérifié : ...
- À valider avec le prospect : N points (docs/contenus-a-valider.md)
```

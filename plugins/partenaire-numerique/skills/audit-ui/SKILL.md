---
name: audit-ui
description: Audit express UI du site vitrine (responsive, accessibilite, coherence CSS) en 10 points. Utiliser apres l'ajout d'une section ou avant de montrer une page au client. Pour un audit complet, deleguer a l'agent partenaire-numerique:ui-auditor.
argument-hint: "[fichier.html]"
allowed-tools: Read, Grep, Glob
---

# Skill : Audit UI

Audit express de l'interface. Pour un audit complet, utilise l'agent `partenaire-numerique:ui-auditor`.

## Etapes

1. Lis `public/index.html` et `src/css/components.css`

2. Verifie ces 10 points critiques :
   - [ ] Un seul `<h1>`, hierarchie h2-h6 logique
   - [ ] `aria-label` sur boutons sans texte, `aria-expanded` sur toggles
   - [ ] `:focus-visible` defini (verifier `reset.css`)
   - [ ] Pas de style inline dans le HTML
   - [ ] Variables CSS utilisees (pas de couleurs/tailles en dur)
   - [ ] BEM respecte dans les noms de classes
   - [ ] Mobile-first (styles de base = mobile, media queries = desktop)
   - [ ] Touch targets >= 44px sur les boutons/liens
   - [ ] `<title>` et `<meta description>` presents
   - [ ] `lang` defini sur `<html>`

3. Produis un rapport court :

```
## Audit rapide — [date]
### Score : X/10
- [OK] ...
- [KO] ... → Fix : `code`
### Top 3 actions
1. ...
```

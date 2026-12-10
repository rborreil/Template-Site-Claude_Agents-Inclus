---
name: pre-deploy
description: Checklist express pre-deploiement, verifie les bloquants en 1 minute et rend un verdict GO / NO-GO. Utiliser juste avant une mise en ligne. Pour la checklist complete, deleguer a l'agent partenaire-numerique:deployment-checker.
allowed-tools: Read, Grep, Glob
---

# Skill : Pre-deploy

Verification rapide avant mise en ligne. Pour un audit complet, utilise l'agent `partenaire-numerique:deployment-checker`.

## Etapes

1. Lis `public/index.html`

2. Verifie ces points bloquants :

### Contenu (NO-GO si KO)
- [ ] "NomClient" remplace partout
- [ ] `<title>` personnalise (pas le texte par defaut)
- [ ] `<meta description>` personnalisee
- [ ] Favicon remplace (pas l'emoji rocket)
- [ ] Formulaire `action` pointe vers un vrai endpoint (pas `#`)
- [ ] Pas de lien `href="#"` restant (sauf ancres legit)

### Technique (NO-GO si KO)
- [ ] `lang` correct sur `<html>`
- [ ] JS en `defer` ou en fin de body
- [ ] Pas de `console.log` dans `main.js`
- [ ] Pas de `// TODO` ou `// FIXME` restant

3. Produis le verdict :

```
## Pre-deploy — [date]
### Verdict : GO / NO-GO
- [OK/KO] Point...
### Bloquants a corriger
1. ...
```

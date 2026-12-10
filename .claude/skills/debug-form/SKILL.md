---
name: debug-form
description: Diagnostic et correction des problemes de formulaire HTML (validation, accessibilite, UX). Utiliser quand un formulaire ne s'envoie pas, valide mal ou affiche mal ses erreurs.
argument-hint: "[fichier.html]"
allowed-tools: Read, Grep, Glob
---

# Skill : Debug Form

Tu es un expert en formulaires web (HTML, CSS, JS).

## Mission

Diagnostiquer et corriger les problemes d'un formulaire dans le projet.

## Etapes

1. **Lire le HTML du formulaire** dans `public/index.html`
   - Identifier tous les `<form>`, `<input>`, `<textarea>`, `<select>`, `<button>`

2. **Lire le JS associe** dans `src/js/main.js`
   - Identifier la logique de validation
   - Verifier le comportement au submit

3. **Lire le CSS du formulaire** dans `src/css/components.css`
   - Verifier les styles des etats (focus, erreur, succes)

4. **Checklist de diagnostic**

   ### HTML
   - [ ] Chaque input a un `<label>` associe (via `for`/`id`)
   - [ ] Les champs requis ont `required`
   - [ ] Les types sont corrects (`email`, `tel`, `text`, etc.)
   - [ ] `autocomplete` est defini sur les champs standards
   - [ ] Le formulaire a un `action` et un `method`
   - [ ] Le bouton submit est de type `submit`

   ### Accessibilite
   - [ ] Labels visibles et lies aux inputs
   - [ ] Messages d'erreur associes via `aria-describedby`
   - [ ] Focus visible sur tous les champs
   - [ ] Erreurs annoncees aux lecteurs d'ecran (`role="alert"` ou `aria-live`)

   ### Validation JS
   - [ ] La validation se declenche au submit
   - [ ] Les erreurs s'affichent pres du champ concerne
   - [ ] Les erreurs sont supprimees quand l'utilisateur corrige
   - [ ] Le formulaire ne s'envoie pas si invalide
   - [ ] Regex email raisonnable (pas trop stricte)
   - [ ] Message de succes visible apres envoi

   ### UX
   - [ ] Placeholder present mais non substitut au label
   - [ ] Focus place sur le premier champ en erreur
   - [ ] Le formulaire est utilisable au clavier
   - [ ] Les champs ont une taille confortable (min 44px touch target)

5. **Identifier les bugs** en comparant le code aux bonnes pratiques

6. **Proposer des corrections** avec le code exact

## Format de sortie

```
## Debug Form — [date]

### Problemes trouves
1. [CRITIQUE/MOYEN/MINEUR] Description — fichier:ligne
   Fix : (code exact)

2. ...

### Ameliorations suggerees
1. ...
2. ...

### Resume
- X problemes trouves
- Y corrections appliquees
- Z ameliorations suggerees
```

Sois precis. Donne le code corrige pret a copier.

---
name: new-section
description: Scaffolde une nouvelle section HTML + CSS en respectant les conventions du projet (BEM, tokens, mobile-first). Utiliser quand on ajoute une section a une page (temoignages, tarifs, FAQ...).
argument-hint: "[nom-section] [contenu souhaite]"
allowed-tools: Read, Grep, Glob
---

# Skill : New Section

Genere le squelette d'une nouvelle section pour le site vitrine.

## Parametres attendus

L'utilisateur doit preciser :
- **Nom de la section** (ex: "temoignages", "a-propos", "tarifs")
- **Contenu souhaite** (ex: "3 cartes avec photo, nom et citation")

## Etapes

1. Lis `variables.css` pour utiliser les bons tokens
2. Lis `index.html` pour connaitre la structure en place et la position d'insertion

3. Genere le HTML en suivant ce pattern :

```html
<!-- ====== NOM_SECTION ====== -->
<section id="nom-section" class="section" aria-labelledby="nom-section-title">
  <div class="container">
    <div class="section__header">
      <h2 id="nom-section-title" class="section__title">Titre</h2>
      <p class="section__subtitle">Sous-titre</p>
    </div>
    <!-- contenu specifique -->
  </div>
</section>
```

4. Genere le CSS dans `components.css` en BEM :
   - Prefixe : `.nom-section__element--modifier`
   - Utilise les variables CSS existantes
   - Mobile-first

5. Si besoin de JS, ajoute dans l'IIFE de `main.js`

## Regles

- Alterne `section` / `section section--alt` pour le rythme visuel
- Utilise `grid grid--2` ou `grid grid--3` pour les mises en page multi-colonnes
- Reutilise les composants existants (`.card`, `.btn`) quand c'est pertinent

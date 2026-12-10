---
name: proposition-commerciale
description: Rédige une proposition commerciale chiffrée pour un prospect à partir du catalogue interne et des abonnements, en respectant les décisions validées (prix HT, franchise de TVA, programme pilote, honnêteté). Utiliser quand on prépare un devis, une offre ou une proposition après une visite, un bilan ou un prototype.
argument-hint: "[prospect] [besoin ou notes de visite]"
allowed-tools: Read, Grep, Glob, Write, Edit
---

# Skill : Proposition commerciale

Prospect et contexte : `$ARGUMENTS`

## 1. Sources à lire, dans cet ordre

Dans l'écosystème commercial (`robinborreil_test_claude`) :

1. `07-roadmap/suivi-projet.md`, tableau « Décisions validées » : **la décision la plus récente l'emporte**.
2. `03-commercial/offers/catalogue-interne.md` : produits vitrines, prestations à la demande, grille d'interventions ponctuelles, déplacements, ce qu'on ne vend pas.
3. `03-commercial/offers/abonnements.md` : formules, temps inclus, exclusions, engagement.
4. `00-strategy/secteurs.md` : arguments et produit d'entrée du secteur du prospect.
5. Les notes de visite, le bilan, ou le prototype du prospect s'ils existent (`03-commercial/proposals/`, dépôt du prototype).

Ne jamais inventer un prix. Une prestation absente du catalogue est chiffrée avec la grille d'interventions ponctuelles (demi-journée 300 €, journée 550 €) et signalée à Rob comme « hors catalogue ».

Si ces fichiers sont introuvables (autre dépôt), demander à Rob le chemin de l'écosystème commercial plutôt que de deviner les prix.

## 2. Construire l'offre

- **Un produit vitrine principal** qui répond au problème exprimé, au plus deux options. L'artisan doit décider, pas comparer.
- **La suite naturelle** indiquée par le catalogue (Entretien 49 €/mois après un site, Accompagnement 149 €/mois après « Gagner du temps »).
- **Bilan à 290 €** : s'il a été payé dans les 60 derniers jours, le déduire et l'écrire.
- **Programme pilote** : le proposer seulement s'il reste des places (vérifier dans `suivi-projet.md`) et si le secteur est prioritaire. Contreparties écrites noir sur blanc (mesure avant/après, témoignage, étude de cas autorisée).
- **Déplacements** selon la règle du catalogue (inclus dans environ 40 km au Pays basque).
- Vérifier « Ce qu'on ne vend pas » : si la demande en relève, le dire et orienter vers un partenaire.

## 3. Règles de rédaction

- Vouvoiement, phrases courtes, vocabulaire du client (pas de « cadrage », « livrable », « MVP »).
- Tous les prix en **HT**, avec la mention « TVA non applicable, art. 293 B du CGI ».
- Acompte : 30 % à la commande, 50 % pour une entreprise en création.
- Les comptes et noms de domaine restent au nom du client. Coûts tiers souscrits par le client ou refacturés au réel.
- **Honnêteté** : aucun résultat promis (jamais de position Google garantie), aucun chiffre ni témoignage inventé. Références : seulement les clients réels listés dans `suivi-projet.md` ; les autres sites sont des « projets de démonstration ».
- Validité de l'offre : 30 jours.

## 4. Structure du document

Fichier : `03-commercial/proposals/AAAA-MM-JJ-<prospect>.md`

```markdown
# Proposition pour [Prospect]

[Date] · Robin Borreil, partenaire numérique · Pays basque

## Ce que j'ai compris
2 à 4 phrases sur la situation et le problème, avec les mots du client.

## Ce que je propose
Produit, ce qui est livré (liste), délai, ce qui est attendu du client.

## Le prix
| Prestation | Prix HT |
| --- | --- |
| ... | ... |
| **Total** | **... €** |
TVA non applicable, art. 293 B du CGI. Acompte de 30 % à la commande.

## Et ensuite
Abonnement conseillé, en une phrase et un prix mensuel. Facultatif.

## Ce qui n'est pas compris
Coûts tiers, contenus longs, photos...

## Prochaine étape
Une seule action, datée.

Offre valable 30 jours.
```

## 5. Contrôle avant de rendre la main

- [ ] Chaque prix retrouvé tel quel dans le catalogue, les abonnements ou une décision validée (citer la ligne source à Rob)
- [ ] Total recalculé
- [ ] Mention TVA présente
- [ ] Aucun témoignage, chiffre ou référence non vérifiés
- [ ] Une seule prochaine étape

Puis montrer la proposition à Rob avec la liste des hypothèses à confirmer. Pour la version client, proposer `/partenaire-numerique:export-pdf` (mise en page avec `03-commercial/print-sources/print-base.css`, `--mention ""`, sortie dans `exports/`).

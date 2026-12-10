# partenaire-numerique

Plugin Claude Code personnel de Rob : les agents et skills qui servent à construire, auditer, corriger et livrer des sites vitrines de TPE/PME, réutilisables dans tous les projets sans copier le dossier `.claude/`.

## Installation (une fois par machine)

```bash
claude plugin marketplace add rborreil/Template-Site-Claude_Agents-Inclus
claude plugin install partenaire-numerique@rborreil-plugins
```

Le plugin est alors actif dans tous les projets (portée utilisateur). Mise à jour : `claude plugin marketplace update rborreil-plugins`, ou automatique si l'auto-update est activé.

Dans un projet créé depuis ce template, `.claude/settings.json` déclare déjà le marketplace et active le plugin : Claude Code propose l'installation après la confiance accordée au dossier.

## Contenu

Les noms sont préfixés par `partenaire-numerique:`.

| Type  | Nom                  | Rôle                                         | Outils / modèle        |
|-------|----------------------|----------------------------------------------|------------------------|
| Agent | `frontend-builder`   | Construit sections, pages et composants      | Tous / session         |
| Agent | `ui-auditor`         | Audit UI/UX, accessibilité, responsive, SEO  | Lecture seule / sonnet |
| Agent | `bug-hunter`         | Détecte et corrige les bugs                  | Tous / session         |
| Agent | `reviewer`           | Revue de code avant livraison client         | Lecture seule / sonnet |
| Agent | `deployment-checker` | Checklist pré-production, verdict GO/NO-GO   | Lecture + Bash / haiku |
| Skill | `/partenaire-numerique:audit-ui`    | Audit express en 10 points    | |
| Skill | `/partenaire-numerique:debug-form`  | Diagnostic de formulaire      | |
| Skill | `/partenaire-numerique:new-section` | Scaffolding d'une section     | |
| Skill | `/partenaire-numerique:pre-deploy`  | Checklist express pré-déploiement | |
| Skill | `/partenaire-numerique:prototype-client` | Prototype de prospection (noindex, bandeau, simulations signalées, 4 docs) | |
| Skill | `/partenaire-numerique:proposition-commerciale` | Proposition chiffrée depuis le catalogue et les abonnements | |
| Skill | `/partenaire-numerique:export-pdf` | Export HTML vers PDF A4 (`scripts/render.py`) | |

Les agents lisent le `CLAUDE.md` du projet pour en suivre les conventions.

## Faire évoluer le plugin

1. Ajouter une skill dans `skills/<nom>/SKILL.md` ou un agent dans `agents/<nom>.md`.
2. Vérifier : `claude plugin validate ./plugins/partenaire-numerique` puis `claude plugin validate .` à la racine du dépôt.
3. Augmenter `version` dans `.claude-plugin/plugin.json`, sinon les machines déjà installées ne reçoivent pas la mise à jour.
4. Tester en local sans installer : `claude --plugin-dir ./plugins/partenaire-numerique`.

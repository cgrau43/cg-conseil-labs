# Revue de publication — édition PUBLIC_READY

**Aucune publication autorisée par ce document** tant qu'un GO humain n'a pas
été donné pour remote / GitHub. PUBLIC_OK qualifie la sanitation de cette
édition, pas une qualification opérationnelle.

Cette édition a été reconstruite comme snapshot indépendant : seuls des artefacts
pédagogiques génériques y figurent. Aucun historique antérieur n'est repris.

| Fichier | Statut | Motif |
|---|---|---|
| `.gitignore` | PUBLIC_OK | Règles génériques ; aucune donnée d'exploitation. |
| `LICENSE` | PUBLIC_OK | Notice des deux régimes (MIT / CC BY-NC 4.0). |
| `LICENSE-MIT` | PUBLIC_OK | Texte MIT pour le logiciel. |
| `LICENSE-CC-BY-NC-4.0` | PUBLIC_OK | Notice CC BY-NC 4.0 pour la documentation. |
| `PUBLICATION_REVIEW.md` | PUBLIC_OK | Revue de l'édition publiable. |
| `README.md` | PUBLIC_OK | Présentation Labs ; liens publics vérifiés. |
| `architectures/Architecture_ONTAP_PROD_PRA_Generique.md` | PUBLIC_OK | Schéma pédagogique générique. |
| `automation/README.md` | PUBLIC_OK | Commandes de qualification offline. |
| `collectors/README.md` | PUBLIC_OK | Documentation de l'adaptateur. |
| `collectors/__init__.py` | PUBLIC_OK | Package sans connexion implicite. |
| `collectors/base_collector.py` | PUBLIC_OK | Interface abstraite multi-vendor. |
| `collectors/ontap_collector.py` | PUBLIC_OK | Adaptateur à lecteur injecté. |
| `collectors/ontap_rest_shared.py` | PUBLIC_OK | Helpers durée/complétude. |
| `docs/competencies.md` | PUBLIC_OK | Cartographie des compétences illustrées. |
| `docs/methodology.md` | PUBLIC_OK | Méthode observer / expliquer / qualifier. |
| `docs/sanitization-policy.md` | PUBLIC_OK | Politique de sanitation. |
| `qualification/RESULTS.md` | PUBLIC_OK | Résultats offline synthétiques. |
| `qualification/scan_publication.py` | PUBLIC_OK | Scanner de publication. |
| `qualification/test_collectors.py` | PUBLIC_OK | Tests synthétiques. |
| `qualification/test_scan.py` | PUBLIC_OK | Tests du scanner. |
| `reporting/daily_report.md` | PUBLIC_OK | Modèle vierge. |
| `reporting/monthly_report.md` | PUBLIC_OK | Modèle vierge. |
| `reporting/pra_report.md` | PUBLIC_OK | Modèle vierge. |
| `runbooks/PRA_CIFS_Runbook_Generique.md` | PUBLIC_OK | Procédure générique non exécutée. |
| `runbooks/PRA_VM_Runbook_Generique.md` | PUBLIC_OK | Procédure générique non exécutée. |
| `terraform/README.md` | PUBLIC_OK | Cadre IaC ; modules absents de cette édition. |

## Hors édition (non présents)

Les récits d'exploitation, modules Terraform ONTAP et tout contenu encore
REVIEW_REQUIRED ou PRIVATE ont été exclus de ce snapshot. Ils n'apparaissent
dans aucun commit de cet historique.

## Licences appliquées

Décision humaine : **régime dual**.

| Régime | Périmètre |
|---|---|
| **MIT** | `collectors/*.py`, `qualification/*.py`, autres sources Python exécutables |
| **CC BY-NC 4.0** | README, documentation, architectures, runbooks, reporting, méthodologies, contenus rédactionnels (y compris `*.md` adjacents au code) |

Voir [LICENSE](LICENSE), [LICENSE-MIT](LICENSE-MIT), [LICENSE-CC-BY-NC-4.0](LICENSE-CC-BY-NC-4.0).

## Avant publication GitHub

- Choisir l'identité Git exacte (auteur/committer). L'identité actuelle
  `CG CONSEIL <labs@users.noreply.local>` est locale et **à finaliser** ;
  ne pas inventer d'adresse GitHub noreply.
- Le commit racine pourra être amendé après choix de l'identité, avant remote.
- Aucun remote tant que le GO humain n'est pas donné.

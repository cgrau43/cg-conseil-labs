# CG CONSEIL Labs

Méthodes et artefacts pédagogiques pour passer d'une infrastructure observée
à une reprise vérifiable : collecte, capacité, réplication, automatisation et
validation métier.

Ce dépôt distingue clairement les modèles, les tests offline et ce qui n'a pas
encore été établi en environnement. Aucun résultat opérationnel client n'est
revendiqué ici.

## Choisir son entrée

- **Responsable Infrastructure** : [architecture PRA](architectures/Architecture_ONTAP_PROD_PRA_Generique.md),
  [méthode d'audit](docs/methodology.md), [reporting MCO](reporting/daily_report.md),
  [runbooks VM](runbooks/PRA_VM_Runbook_Generique.md) et [SMB](runbooks/PRA_CIFS_Runbook_Generique.md).
- **Ingénieur / Architecte** : [collecteurs et ressources REST](collectors/README.md),
  [cadre IaC](terraform/README.md), [qualification automatisée](automation/README.md).
- **Direction IT** : [compétences illustrées](docs/competencies.md) et
  [méthodologie](docs/methodology.md) — pour comprendre la démarche sans prérequis
  d'exploitation.

## Ce que vous trouverez

| Problème traité | Artefact | Technologie | Niveau de preuve |
|---|---|---|---|
| Uniformiser une collecte | [Adaptateur](collectors/ontap_collector.py) | Python, ressources REST ONTAP | Tests offline synthétiques |
| Visualiser les dépendances de reprise | [Architecture](architectures/Architecture_ONTAP_PROD_PRA_Generique.md) | Stockage, réseau, applications | Schéma pédagogique |
| Préparer un exercice reproductible | [Runbook VM](runbooks/PRA_VM_Runbook_Generique.md) / [SMB](runbooks/PRA_CIFS_Runbook_Generique.md) | Virtualisation, NAS | Modèles non exécutés |
| Rapporter sans masquer les inconnues | [Quotidien](reporting/daily_report.md), [mensuel](reporting/monthly_report.md), [PRA](reporting/pra_report.md) | Markdown | Modèles vierges |
| Déclarer stockage et réplication | [Cadre IaC](terraform/README.md) | Terraform, ONTAP | Modules non publiés dans cette édition |

## Essayer sans infrastructure

Python 3.10 ou ultérieur, aucune dépendance externe :

```sh
python3 -m unittest discover -s qualification -p 'test_*.py' -v
python3 qualification/scan_publication.py
```

Aucun équipement contacté. Aucun credential requis.

## Transparence

[Compétences illustrées](docs/competencies.md) · [Méthodologie](docs/methodology.md) ·
[Sanitation](docs/sanitization-policy.md) · [Revue de publication](PUBLICATION_REVIEW.md) ·
[Qualification](qualification/RESULTS.md).

## À propos

[CG CONSEIL](https://cg-conseil.com) — expert NetApp indépendant (MCO, PRA, audit).

[LinkedIn CG CONSEIL](https://www.linkedin.com/company/cg-conseil-infra)

## Licence

Régime dual — voir [LICENSE](LICENSE) :

- **Code** (`collectors/*.py`, `qualification/*.py`) : [MIT](LICENSE-MIT)
- **Documentation / contenu** : [CC BY-NC 4.0](LICENSE-CC-BY-NC-4.0)

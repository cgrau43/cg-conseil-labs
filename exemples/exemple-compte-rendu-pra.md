# Synthèse pour la direction

Exemple fictif. L'entreprise, les noms et tous les chiffres sont inventés.

Le test montre que l'activité peut redémarrer sur le site de secours. La comptabilité a dépassé l'objectif de 35 minutes, à cause d'un serveur oublié dans la procédure. La correction est simple. Un nouveau test est proposé pour le confirmer.

## Résultat par application

| Application | Objectif de reprise | Temps mesuré | Verdict |
|---|---|---|---|
| Fichiers partagés | 2 h | 1 h 10 | Conforme |
| Messagerie interne | 4 h | 2 h 45 | Conforme |
| Comptabilité | 4 h | 4 h 35 | Hors objectif |

## Données retrouvées

| Application | Perte maximale acceptée | Perte mesurée | Contrôle métier |
|---|---|---|---|
| Fichiers partagés | 4 h | 2 h | Validé |
| Messagerie interne | 4 h | 1 h | Validé |
| Comptabilité | 4 h | 1 h | Validé |

## Ce que le test a révélé

- 🟢 [OK] Les données répliquées sont lisibles et complètes
- 🟢 [OK] Le test n'a eu aucun effet sur la production
- 🟠 [ALERTE] La comptabilité dépend d'un serveur absent de la procédure

## Actions

| Action | Responsable | Échéance |
|---|---|---|
| Ajouter le serveur manquant à la procédure | Équipe infrastructure | 1 semaine |
| Refaire le test de la comptabilité | Consultant et métier | 1 mois |

## Preuves conservées

- Horodatage de chaque étape
- Point de données restauré pour chaque application
- Validation signée par chaque responsable métier

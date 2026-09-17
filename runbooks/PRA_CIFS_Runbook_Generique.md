# Runbook PRA CIFS / SMB — générique

**Procédure à adapter et valider en laboratoire ; aucune commande automatique.**
Modèle pédagogique pour préparer un exercice de restauration NAS/SMB isolé.

1. **Autoriser et borner** : définir périmètre, responsable de décision, objectifs,
   fenêtre et critères d'arrêt. Sans ces éléments, ne pas commencer.
2. **Contrôler les prérequis** : capacité temporaire, point récupérable, dépendances,
   compatibilité des outils, isolation réseau et procédure de retour validée.
3. **Établir le point de départ** : consigner état initial et fraîcheur des données.
   Distinguer l'heure du point récupérable et l'heure de début d'intervention.
4. **Préparer la restauration isolée** : Vérifier dépendances d'identité, autorisations de partage et ACL. Restaurer dans un espace isolé ; tester lecture, intégrité et refus d'accès pour un rôle non autorisé. Ne pas réutiliser un nom de service actif.
5. **Valider** : vérifier données et application avec le propriétaire fonctionnel ;
   chronométrer les étapes. Échec ou inconnue signifie NON QUALIFIÉ, pas succès.
6. **Revenir à l'état prévu** : appliquer le retour approuvé, vérifier l'absence
   d'effet sur l'exploitation et faire valider tout nettoyage avant suppression.
7. **Conclure** : consigner résultat, limites et actions dans le
   [rapport PRA](../reporting/pra_report.md). Faire signer la recette technique et métier.

## Arrêt immédiat

Isolation douteuse, capacité insuffisante, point de reprise incohérent ou effet sur
un service actif : arrêter, préserver les observations et escalader à l'exploitant.
Une bascule réelle et une resynchronisation nécessitent une procédure séparée,
spécifique au site, avec validation explicite. Aucun ordre mutateur n'est fourni ici.

## Preuves à conserver dans l'espace privé d'exploitation

Horodatages, point de données, critères d'intégrité, validation fonctionnelle,
durée de reprise et état après retour. Ne diffuser que des synthèses anonymisées.

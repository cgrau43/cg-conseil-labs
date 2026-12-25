# Prouver que vos données redémarrent

Ce dossier montre ce que CG CONSEIL remet après une campagne de tests sur une infrastructure NetApp et VMware : une cartographie des pannes possibles, des tests ciblés, et un rapport écrit pour chacun.

**Un exemple inspiré de tests réels.** Le client, les noms de serveurs, les adresses et les références techniques ont été retirés ou remplacés. Les horaires, les durées et les volumes ont été modifiés : ils illustrent la méthode et ne sont pas des mesures relevées chez un client.

## L'essentiel pour la direction

| Test                             | Ce qui a été vérifié                                           | Reprise technique (exemple)      | Verdict |
|----------------------------------|----------------------------------------------------------------|---------------------------------|---------|
| 1\. Partage de fichiers          | Les fichiers s’ouvrent et s’écrivent depuis le site de secours | Environ 26 min                  | Réussi  |
| 2\. Machine virtuelle            | Le serveur redémarre sur le site de secours                    | Environ 32 min                  | Réussi  |
| 3\. Serveur avec base de données | Windows démarre et les bases sont en ligne                     | Environ 41 min après l’allumage | Réussi  |

Dans les trois cas, la réplication vers le site de secours était saine à la fin du test.

## Ce que ces tests ne prouvent pas encore

Ce sont des tests partiels. Ils ne valent pas une bascule complète du site. Restent à tester : l'accès de tous les utilisateurs, l'annuaire et les noms réseau, et la validation des applications par les métiers.

## La méthode, en quatre temps

| Étape             | Ce que nous faisons                                                      | Ce que vous recevez                 |
|-------------------|--------------------------------------------------------------------------|-------------------------------------|
| 1\. Prioriser     | Un questionnaire : quels serveurs et quels partages redémarrer d’abord ? | La liste validée de vos priorités   |
| 2\. Cartographier | Toutes les pannes possibles, et la façon de reprendre pour chacune       | La cartographie des tests           |
| 3\. Tester        | Un cas à la fois, avec retour à la normale vérifié                       | Un compte rendu horodaté            |
| 4\. Rapporter     | Mesures, écarts, preuves et suites à donner                              | Un rapport lisible par la direction |

# Questionnaire et cartographie

## Les questions posées avant tout test

| Question                                                                         | Pourquoi elle compte                                          |
|----------------------------------------------------------------------------------|---------------------------------------------------------------|
| Quels serveurs sont indispensables à une activité minimale, et dans quel ordre ? | Le site de secours a rarement la place de tout redémarrer     |
| Quels partages de fichiers faut-il rouvrir en premier ?                          | Un partage prioritaire peut dépendre d’un ensemble plus large |
| L’annuaire et les noms réseau fonctionnent-ils sans le site principal ?          | Sans eux, un serveur redémarré reste inaccessible             |
| Quels serveurs du site de secours peut-on arrêter en cas de sinistre ?           | Cela libère de la puissance pour les priorités                |
| Qui valide, côté métier, que l’application fonctionne ?                          | Un serveur allumé ne prouve pas que le métier peut travailler |

## Cartographie 1 : le site principal fonctionne, une donnée est perdue

| Situation                         | Méthode de récupération                                | Test                             |
|-----------------------------------|--------------------------------------------------------|----------------------------------|
| Fichier ou dossier supprimé       | Snapshot local, ou copie distante si nécessaire        | À planifier                      |
| Fichier modifié ou chiffré        | Copie saine antérieure, restauration ciblée            | À planifier, sur données de test |
| Partage indisponible              | Contrôle de la SVM, du volume, du partage et des accès | À planifier                      |
| Volume perdu ou corrompu          | Restauration depuis Snapshot ou copie distante         | Sous prérequis                   |
| Machine virtuelle ou disque perdu | Restauration avec SnapCenter                           | À planifier                      |
| Datastore VMware indisponible     | Copie du volume ou du LUN, puis remontage              | En environnement isolé           |
| Base SQL perdue                   | Copie adaptée, contrôle par l’équipe base de données   | Sous prérequis                   |
| vCenter inutilisable              | Procédure de restauration de l’appliance               | À étudier                        |

# Cartographie du site de secours

## Cartographie 2 : le site principal est indisponible

| Situation                                      | Méthode de reprise                                          | Test                      |
|------------------------------------------------|-------------------------------------------------------------|---------------------------|
| Perte du partage de fichiers                   | SVM-DR, activation des partages au secours                  | Rapport 1                 |
| Perte de VMware ou du stockage SAN             | SnapMirror, LUN, datastore, démarrage sur l’hôte de secours | Rapport 2                 |
| Serveur avec base SQL sur disque dédié         | FlexClone, datastore, disque RDM, démarrage de SQL Server   | Rapport 3                 |
| vCenter principal inaccessible                 | Hôte ESXi autonome, puis vCenter au secours                 | Prioritaire               |
| Plusieurs serveurs prioritaires                | Démarrage ordonné, selon la capacité du secours             | Après le questionnaire    |
| Annuaire et noms réseau                        | Contrôle avec les équipes concernées                        | À coordonner              |
| Retour en production sans écriture au secours  | Arrêt, resynchronisation, protection rétablie               | Rapports 1 et 2           |
| Retour en production avec écritures au secours | Conserver les écritures, bascule inverse                    | Procédure dédiée          |
| Sinistre touchant plusieurs services           | Reprise coordonnée des fichiers et des serveurs             | Après le plan de capacité |

## L'architecture testée

Production (**NetApp AFF**, Fichiers, VMware, SQL Server, Sauvegardes SnapCenter) → SnapMirror → site de secours (**NetApp FAS**, Copies répliquées, Hôte VMware ESXi de secours)

## Trois façons de tester, selon le risque accepté

| Méthode                       | Principe                                             | Effet sur la réplication         |
|-------------------------------|------------------------------------------------------|----------------------------------|
| SVM-DR (rapport 1)            | Le serveur de fichiers complet est activé au secours | Interrompue, puis resynchronisée |
| Bascule de volume (rapport 2) | Le volume répliqué devient modifiable au secours     | Interrompue, puis resynchronisée |
| FlexClone (rapport 3)         | Le test se fait sur un clone de la copie             | Aucune interruption              |

Limites du périmètre : CG CONSEIL intervient sur NetApp, le SAN et VMware. L’annuaire, le réseau et la validation des applications restent du ressort des équipes concernées.

# Partage de fichiers CIFS

**Verdict : réussi.** Scénario : le serveur de fichiers de production tombe, sans dernière synchronisation. Le test porte sur un environnement de recette.

- Reprise technique : ≈ 26 min
- Âge de la copie : ≈ 12 h
- Resynchronisation : ≈ 2 min
- Protection finale : Saine

Production (**SVM_FICHIERS**, Partage PARTAGE_01) → SnapMirror SVM-DR → site de secours (**SVM_FICHIERS_PRA**, Partage PARTAGE_01)

## Déroulé

| Étape                 | Constat                                                             | Résultat |
|-----------------------|---------------------------------------------------------------------|----------|
| Contrôles préalables  | Aucun utilisateur connecté, aucun fichier ouvert, réplication saine | Conforme |
| Panne simulée         | Arrêt du serveur de fichiers de production                          | Réussi   |
| Rupture SnapMirror    | Quiesce puis break : la copie devient modifiable                    | Réussi   |
| Activation au secours | SVM démarrée, volumes en lecture et écriture                        | Réussi   |
| Réseau de secours     | Passerelle adaptée, deux interfaces créées et actives               | Réussi   |
| Annuaire              | Les deux nœuds joignent le contrôleur de domaine                    | Réussi   |
| Accès utilisateur     | Partage ouvert et dossier créé depuis un poste de test              | Réussi   |
| Retour en production  | Secours arrêté, production redémarrée                               | Réussi   |
| Protection rétablie   | Resynchronisation terminée, relation saine                          | Réussi   |

## Indicateurs et limites

La copie datait de la nuit précédente, à 3 h. En cas de vrai sinistre à ce moment-là, le travail de la journée aurait pu être perdu. Aucune perte n’a été constatée pendant le test. Le délai de 26 minutes est indicatif : il ne valide pas un objectif contractuel (RTO).

# Écarts, suites et preuves

## Écarts constatés

| Réf. | Constat                                                                                        | Suite donnée                      |
|------|------------------------------------------------------------------------------------------------|-----------------------------------|
| E01  | Le secours est sur disques mécaniques, la production sur SSD : performances moindres attendues | Accepté                           |
| E02  | Le réseau du secours est différent : l’accès dépend de la mise à jour des noms réseau          | Étape à ajouter à la procédure    |
| E03  | Une interface réseau a demandé une option particulière à la création                           | Commande à documenter             |
| E04  | Une commande de resynchronisation envoyée deux fois, sans incident                             | Vérifier l’état avant de relancer |
| E05  | Droits détaillés et accès de tous les utilisateurs non testés                                  | Hors périmètre, prochain test     |

## Améliorations pour le prochain test

| Réf. | Action                                                                                             | Priorité |
|------|----------------------------------------------------------------------------------------------------|----------|
| P01  | Horodater chaque étape critique : arrêt, activation, premier accès, retour, fin de synchronisation | Haute    |
| P02  | Conserver les sorties ONTAP, les numéros de tâches et les captures                                 | Haute    |
| P03  | Mettre à jour la procédure de bascule et la faire valider                                          | Haute    |

## Preuves et niveau de preuve

| Contrôle                                    | Preuve                         | Nature                   |
|---------------------------------------------|--------------------------------|--------------------------|
| Accès au partage de secours                 | Capture d’écran                | Preuve directe           |
| Création d’un dossier                       | Capture d’écran                | Preuve directe           |
| Arrêt et démarrage des serveurs de fichiers | Numéros de tâches ONTAP        | Consigné au compte rendu |
| Rupture et reprise de la réplication        | État de la relation SnapMirror | Consigné au compte rendu |

Le rapport distingue toujours ce qui est prouvé par une capture de ce qui est consigné par le consultant. Les captures ne sont pas reproduites ici, pour protéger le client.

**Conclusion.** Le partage de fichiers peut être rouvert depuis le site de secours, puis revenir en production, avec une réplication rétablie.

# Machine virtuelle VMware

**Verdict : réussi.** Un serveur d’administration est arrêté en production, puis redémarré sur le site de secours à partir de la copie NetApp.

- Reprise technique : ≈ 32 min
- Données resynchronisées : ≈ 42 Go
- Resynchronisation : \< 9 min
- Protection finale : Saine

## Déroulé

| Étape                    | Constat                                                | Résultat |
|--------------------------|--------------------------------------------------------|----------|
| 1\. Arrêt en production  | Arrêt volontaire du serveur, réplication saine         | Réussi   |
| 2\. Rupture SnapMirror   | Volume de secours accessible en lecture et écriture    | Réussi   |
| 3\. Présentation SAN     | LUN présenté en Fibre Channel, détecté par l’hôte ESXi | Réussi   |
| 4\. Montage du datastore | Copie montée en conservant sa signature VMFS           | Réussi   |
| 5\. Démarrage au secours | Serveur enregistré, démarré, services actifs           | Réussi   |
| 6\. Nettoyage            | Serveur retiré sans effacer les fichiers, LUN démonté  | Réussi   |
| 7\. Resynchronisation    | De la production vers le secours, sans échec           | Réussi   |
| 8\. Retour en production | Redémarrage et fonctionnement vérifiés                 | Réussi   |

## La réplication, avant, pendant et après

- **AVANT :** Snapmirrored, Healthy, Production active
- **PENDANT :** Broken-off, Healthy, Secours modifiable
- **APRÈS :** Snapmirrored, Healthy, Protection rétablie

## À retenir

| Point                                                          | Conséquence                                                  |
|----------------------------------------------------------------|--------------------------------------------------------------|
| La bascule porte sur le volume entier, pas sur un seul serveur | Placer ensemble les serveurs qui doivent redémarrer ensemble |
| La copie avait environ 21 heures au moment du test             | Vérifier avec le métier si une copie par nuit suffit         |
| L’accès par le réseau n’a pas été testé au secours             | À inclure dans le prochain test                              |

# Serveur avec base de données SQL

**Verdict : réussi.** Le serveur d’un logiciel de gestion est reconstruit au secours à partir de clones, **sans interrompre la réplication**.

- Allumage → bases : ≈ 41 min
- SQL Server actif : ≈ 15 min
- Bases en ligne : Des dizaines
- Réplication : Jamais coupée

## Déroulé

| Étape                       | Constat                                                                    | Résultat                |
|-----------------------------|----------------------------------------------------------------------------|-------------------------|
| 1\. Choix des copies        | Un Snapshot pour le système, un pour les données SQL                       | Conforme                |
| 2\. FlexClone               | Création bloquée par une liste d’agrégats autorisés, corrigée puis réussie | Réussi après correction |
| 3\. Présentation SAN        | Deux LUN en Fibre Channel, quatre chemins chacun                           | Réussi                  |
| 4\. Datastore et disque RDM | Nouvelle signature VMFS, disque de données SQL reconstruit et rattaché     | Réussi                  |
| 5\. Démarrage isolé         | Carte réseau déconnectée : aucun conflit avec la production                | Réussi                  |
| 6\. Contrôles               | Windows démarré, disque de données lisible, SQL actif, bases en ligne      | Réussi                  |
| 7\. Nettoyage               | Serveur de test, LUN et clones supprimés                                   | Réussi                  |
| 8\. Réplication             | Les deux relations SnapMirror sont saines                                  | Conforme                |

## Indicateurs et limites

| Point                                                                   | Interprétation                                                                     |
|-------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| Environ 10 heures d’écart entre la copie du système et celle des données | Ce n’est pas une perte de données. La cohérence de l’application reste à contrôler |
| Durée mesurée à partir de l’allumage                                    | Le clonage et la reconstruction, réalisés avant, ne sont pas comptés               |
| Reprise faite sans SnapCenter                                           | La reprise reste possible si l’outil de sauvegarde est lui aussi perdu             |

**Suite proposée.** Un test avec les équipes métier : ouvrir le logiciel, contrôler les données, puis mesurer le délai de reprise (RTO) et la perte de données (RPO) face aux objectifs.

# À quoi servent ces preuves

NIS 2 concerne de nombreux secteurs. DORA concerne la finance. Les deux textes européens demandent de tester la reprise et d’en garder la trace.

## NIS 2 : référentiel ReCyF de l’ANSSI

| Ce qui est attendu                                                                 | Repère      | Dans ce dossier                  | Reste à faire                             |
|------------------------------------------------------------------------------------|-------------|----------------------------------|-------------------------------------------|
| Tester les sauvegardes et la restauration au moins une fois par an                 | Objectif 13 | Cartographie et rapports 1 à 3   | Tester aussi les restaurations SnapCenter |
| Définir la durée d’arrêt et la perte de données admissibles (entités essentielles) | Objectif 13 | Questionnaire, mesures d’exemple | Faire fixer les objectifs par le métier   |
| Tester le plan de reprise au moins tous les trois ans (entités essentielles)       | Objectif 13 | Trois tests partiels             | Un test d’ensemble                        |
| Organiser des exercices de crise                                                   | Objectif 15 | Scénarios réutilisables          | Un exercice avec la direction             |

## DORA : secteur financier

| Ce qui est attendu                                                                 | Repère                       | Dans ce dossier           | Reste à faire                      |
|------------------------------------------------------------------------------------|------------------------------|---------------------------|------------------------------------|
| Tester les plans de continuité au moins une fois par an                            | Article 11                   | Rapports 1 à 3            | Programme annuel                   |
| Tester périodiquement sauvegarde et restauration                                   | Article 12                   | Cartographie et rapports  | Tests SnapCenter                   |
| Inclure des bascules vers l’infrastructure de secours, puis le retour à la normale | Règlement 2024/1774, art. 25 | Rapports 1 et 2           | Durée de fonctionnement au secours |
| Écrire les résultats, traiter les défaillances, informer la direction              | Règlement 2024/1774, art. 25 | Écarts, actions, synthèse | Présentation à la direction        |

Un dossier de ce type fournit des éléments de preuve. Il ne vaut pas attestation de conformité. Le ReCyF est une version de travail de l’ANSSI. Situation au 24 décembre 2026.

## Validation

| Rôle                               | Nom                        | Date et signature |
|------------------------------------|----------------------------|-------------------|
| Expert responsable du test         | Christian Grau, CG CONSEIL |                   |
| Responsable informatique du client |                            |                   |
| Responsable métier                 |                            |                   |

**Et chez vous ?** De quand date votre dernier test de reprise ? Parlons-en : **cg-conseil.com**

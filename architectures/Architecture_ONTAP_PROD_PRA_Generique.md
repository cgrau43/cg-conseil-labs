# Architecture ONTAP PROD / PRA générique

**Schéma pédagogique, non déployé.** Les termes source et secours désignent des
rôles, pas un environnement existant. Ce document décrit une organisation type
pour qualifier une reprise ; il ne décrit pas un déploiement client.

```mermaid
flowchart LR
    A[Applications source] --> B[Stockage ONTAP source]
    B -->|Réplication SnapMirror| C[Stockage ONTAP secours]
    C --> D[Restauration dans une zone de test isolée]
    D --> E[Validation des données et des applications]
    F[Collecte en lecture seule] -.-> B
    F -.-> C
    F --> G[Rapport de capacité et de protection]
```

## Frontières

Séparer administration, réplication et accès aux données ; dimensionner les flux
et les contrôles d'accès. Le réseau de test évite toute collision avec les services
actifs. La gestion des identités et la résolution de noms font partie des dépendances.

## Points à qualifier

| Question | Preuve attendue |
|---|---|
| Les données arrivent-elles au secours ? | État et fraîcheur de chaque relation |
| La capacité permet-elle la reprise ? | Marge et consommation temporaire mesurées |
| Les données sont-elles cohérentes ? | Contrôles d'intégrité et cohérence applicative |
| Le service peut-il redémarrer ? | Test applicatif isolé et chronométré |
| Peut-on revenir à l'exploitation normale ? | Procédure de retour testée |

Une réplication ne remplace pas une sauvegarde indépendante. L'architecture réelle
reste à valider selon le protocole, les versions, les licences et les objectifs métier.
Aucun RPO/RTO ni dimensionnement contractuel n'est garanti par ce dessin.

# Politique de sanitation

Le dépôt public reçoit des copies sélectives relues, jamais l'historique d'un dépôt
de travail, un inventaire complet ou des données d'exploitation.

## Avant acceptation

Retirer les noms de clients, personnes non publiques, identifiants, adresses privées
et publiques, noms de machines, SVM, volumes et VM, WWPN, références de suivi,
URLs internes et chemins locaux. Retirer les credentials, tokens, password,
secret, client_secret, clés API, certificats privés, configurations et journaux.
La présence de ces mots dans cette politique n'est pas une valeur d'authentification.

Remplacer les exemples par des rôles ou des données entièrement synthétiques.
Ne pas publier de hash d'adresse : une pseudonymisation stable reste corrélable.
Examiner aussi commentaires, noms de fichiers, liens, métadonnées et historique Git.

## Contrôles

`python3 qualification/scan_publication.py` analyse le contenu candidat sans
imprimer de valeurs : seulement chemin et type de risque. Le contrôle métier
utilise en complément une liste privée de termes interdits, fournie hors dépôt.
Le scan ne prouve pas l'absence de toute donnée indirectement identifiante.
Aucune liste client ne doit être ajoutée au scanner public.

PUBLIC_OK signifie contenu techniquement publiable après cette revue ; il ne vaut
ni accord du client, ni licence, ni ordre de publication. REVIEW_REQUIRED exige une
revue complémentaire. PRIVATE interdit la copie. Consulter PUBLICATION_REVIEW.md.

Tout récit issu d'un contexte d'exploitation, comme le dossier de test PRA, doit
porter une mention d'anonymisation, signaler les valeurs modifiées et distinguer les résultats prouvés des objectifs.
Les modèles vierges ne sont pas des résultats d'exploitation.

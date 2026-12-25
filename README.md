# CG CONSEIL Labs

**Votre plan de reprise fonctionne-t-il vraiment ? Voici comment je le vérifie.**

Une sauvegarde rassure. Seul un test de reprise prouve que l'activité peut redémarrer. Ce dépôt montre ma méthode, mes procédures et le compte rendu que vous recevez à la fin.

<a href="exemples/exemple-compte-rendu-pra.pdf"><img src="exemples/exemple-compte-rendu-pra.png" alt="Dossier de test PRA NetApp : synthèse pour la direction, trois tests de reprise et méthode en quatre temps" width="560"></a>

[Ouvrir le dossier de test PRA en PDF](exemples/exemple-compte-rendu-pra.pdf) (8 pages) ou [le lire en ligne](exemples/exemple-compte-rendu-pra.md). Il est inspiré de tests réels : un partage de fichiers CIFS, une machine virtuelle VMware et un serveur SQL, repris sur un site de secours NetApp. Les horaires, durées et volumes sont des valeurs d’exemple. Une page fait le lien avec NIS 2 et DORA.

## La méthode, en quatre étapes

1. **Cadrer :** quelles applications d'abord, et combien de temps l'entreprise peut attendre
2. **Tester :** redémarrer dans une zone isolée, sans toucher à la production
3. **Mesurer :** temps de reprise, données retrouvées, validation par les métiers
4. **Corriger :** un plan d'action court, puis un nouveau test

## Par où commencer

| Vous êtes | À lire en premier |
|:--|:--|
| **Dirigeant ou DSI** | [Dossier de test PRA](exemples/exemple-compte-rendu-pra.pdf), puis la [méthode](docs/methodology.md) |
| **Responsable infrastructure** | [Architecture de reprise](architectures/Architecture_ONTAP_PROD_PRA_Generique.md), procédures pour les [machines virtuelles](runbooks/PRA_VM_Runbook_Generique.md) et les [fichiers](runbooks/PRA_CIFS_Runbook_Generique.md) |
| **Ingénieur** | [Collecteurs](collectors/README.md) et [tests](qualification/RESULTS.md) |

Des modèles vierges sont aussi disponibles : rapport [quotidien](reporting/daily_report.md), [mensuel](reporting/monthly_report.md) et [de reprise](reporting/pra_report.md).

## Ce que ce dépôt contient, et ce qu'il ne contient pas

- Les procédures sont des modèles, à adapter à chaque entreprise avant tout usage.
- Le code est testé sur des données fictives, sans équipement réel.
- Le dossier de test PRA est un exemple inspiré de tests réels, avec des horaires, durées et volumes modifiés. Aucune donnée permettant d'identifier un client n'est publiée. Voir la [politique de publication](docs/sanitization-policy.md).

<details>
<summary><b>Lancer les tests</b></summary>
<br>

Python 3.10 ou plus récent, sans dépendance :

```sh
python3 -m unittest discover -s qualification -p 'test_*.py' -v
python3 qualification/scan_publication.py
```

</details>

## Contact

**Christian Grau**, architecte stockage, sauvegarde et cyberrésilience

[cg-conseil.com](https://cg-conseil.com) | [LinkedIn](https://www.linkedin.com/in/christian-grau-07234818) | [christian.grau@cg-conseil.com](mailto:christian.grau@cg-conseil.com)

## Licence

Code sous [licence MIT](LICENSE-MIT), documentation sous [CC BY-NC 4.0](LICENSE-CC-BY-NC-4.0). Détails dans [LICENSE](LICENSE).

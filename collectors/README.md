# Collecte ONTAP : interface avant transport

Trois briques : interface multi-constructeur, helpers de durée/complétude,
adaptateur aux quatre ressources REST ONTAP. Python 3.10 ou ultérieur, bibliothèque
standard uniquement. Cette version ne se connecte à aucun équipement.

```python
from collectors.ontap_collector import ONTAPCollector
collector = ONTAPCollector(read_records=lambda path: [])
assert collector.collect_all()["vendor"] == "netapp-ontap"
```

Cet exemple est un double synthétique, pas une preuve de collecte réelle.
Le lecteur applicatif doit fournir TLS vérifié, pagination complète, délais bornés,
autorisation en lecture seule et erreurs assainies. L'adaptateur ne les implémente
pas et ne doit pas être présenté comme un client réseau sécurisé prêt à déployer.
Les enregistrements restent bruts en mémoire : appliquer une projection adaptée
avant rapport ou diffusion. Aucun anonymiseur par hash d'adresse n'est fourni.

Les exceptions ont un message fixe, mais un débogueur capturant les variables
locales pourrait récupérer les données du lecteur : ne pas activer cette capture.
[Tests offline](../qualification/test_collectors.py).

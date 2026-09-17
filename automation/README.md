# Automatisation locale de qualification

Depuis la racine :

```sh
python3 -m unittest discover -s qualification -p 'test_*.py' -v
python3 qualification/scan_publication.py
git diff --check
```

Aucun accès réseau, aucune collecte d'équipement et aucune publication.
Les tests et le scanner sont dans `qualification/` afin de rester auditables.

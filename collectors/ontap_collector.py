"""Adaptateur de réponses REST ONTAP ; aucun transport réseau embarqué.

Le lecteur injecté réalise un GET et retourne une liste de records décodés.
Il doit gérer TLS, délais, pagination, autorisation et erreurs hors de cet exemple.
Ne pas diffuser ses résultats bruts : ils peuvent identifier un environnement.
"""
from collections.abc import Callable
from .base_collector import StorageCollector


class CollectionUnavailable(RuntimeError):
    """Erreur publique sans copie du message du transport."""


class ONTAPCollector(StorageCollector):
    vendor = "netapp-ontap"

    def __init__(self, read_records: Callable[[str], list[dict]]):
        self._read_records = read_records

    def _read(self, path: str) -> list[dict]:
        failed = False
        result = None
        try:
            result = self._read_records(path)
            failed = not isinstance(result, list) or any(not isinstance(v, dict) for v in result)
        except Exception:
            failed = True
        if failed:
            raise CollectionUnavailable("COLLECTION_UNAVAILABLE")
        return result

    def collect_volumes(self) -> list[dict]:
        return self._read("/api/storage/volumes")

    def collect_alerts(self) -> list[dict]:
        return self._read("/api/support/ems/events")

    def collect_capacity(self) -> list[dict]:
        return self._read("/api/storage/aggregates")

    def collect_replication(self) -> list[dict]:
        return self._read("/api/snapmirror/relationships")

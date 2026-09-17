"""Classe de base abstraite pour tous les collecteurs de stockage (multi-vendor).

Chaque vendor (NetApp ONTAP, Pure Storage, Veeam…) fournit une sous-classe qui
implémente les quatre axes de collecte. Les consommateurs en aval (reporting,
orchestration) ne dépendent que de cette INTERFACE commune, jamais d'un vendor précis.

C'est le socle de la règle d'or vendor-agnostic : ajouter un vendor = un nouveau
fichier `<vendor>_collector.py` héritant de StorageCollector, sans rien réécrire.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class StorageCollector(ABC):
    """Interface commune de collecte. Un vendor = une sous-classe concrète."""

    #: Identifiant du vendor (à surcharger), ex: "netapp-ontap", "pure", "veeam".
    vendor: str = "unknown"

    @abstractmethod
    def collect_volumes(self) -> list[dict]:
        """Volumes / datasets et leur occupation."""

    @abstractmethod
    def collect_alerts(self) -> list[dict]:
        """Alertes / événements (EMS, syslog, jobs en échec…)."""

    @abstractmethod
    def collect_capacity(self) -> list[dict]:
        """Capacité agrégée (agrégats / pools de stockage)."""

    @abstractmethod
    def collect_replication(self) -> list[dict]:
        """Relations de réplication (SnapMirror, ActiveDR, réplication Veeam…)."""

    def collect_all(self) -> dict:
        """Collecte standard : agrège les 4 axes en un dictionnaire commun.

        Méthode CONCRÈTE, identique pour tous les vendors : elle s'appuie sur les
        méthodes abstraites que chaque sous-classe implémente. Un consommateur peut
        donc appeler `collect_all()` sans savoir quel vendor est derrière.
        """
        return {
            "vendor": self.vendor,
            "volumes": self.collect_volumes(),
            "alerts": self.collect_alerts(),
            "capacity": self.collect_capacity(),
            "replication": self.collect_replication(),
        }

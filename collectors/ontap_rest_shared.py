"""Durées ONTAP et statut de complétude, sans données d'environnement."""
import re

CODE_SUCCES = 0
CODE_COLLECTE_INCOMPLETE = 2


def parse_iso_duration(duration: str) -> int:
    """Convertit des jours/heures/minutes/secondes entiers ; refuse l'ambiguïté.

    Les années, mois calendaires et fractions ne sont pas pris en charge.
    Une durée absente ou invalide lève ValueError, elle ne signifie pas zéro.
    """
    if not isinstance(duration, str):
        raise ValueError("INVALID_DURATION")
    match = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?", duration)
    if not match or not any(match.groups()) or duration.endswith("T"):
        raise ValueError("INVALID_DURATION")
    days, hours, minutes, seconds = (int(v or 0) for v in match.groups())
    return days * 86400 + hours * 3600 + minutes * 60 + seconds


def code_de_sortie(data: dict) -> int:
    """Seule une liste explicitement vide prouve la complétude déclarée."""
    return CODE_SUCCES if data.get("sections_absentes") == [] else CODE_COLLECTE_INCOMPLETE

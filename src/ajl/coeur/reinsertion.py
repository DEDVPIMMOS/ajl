"""Remet les valeurs réelles à la place des marqueurs, localement."""


def reinserer(texte: str, table: dict[str, str]) -> str:
    # Les marqueurs les plus longs d'abord, pour éviter les remplacements partiels.
    for marqueur in sorted(table, key=len, reverse=True):
        texte = texte.replace(marqueur, table[marqueur])
    return texte

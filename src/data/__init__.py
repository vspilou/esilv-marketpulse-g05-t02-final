"""Point d'entree unique de la couche donnees."""

import pandas as pd


def get_prices(source: str = "yahoo") -> tuple[pd.DataFrame, str]:
    """Renvoie les trois series alignees et le libelle de leur source.

    Entree : ``"yahoo"`` ou ``"sample"``.
    Sortie : (DataFrame large aligne, libelle). Le libelle vaut ``"Yahoo Finance"`` ou
    ``"Donnees d'exemple hors ligne"`` ; le dashboard l'affiche tel quel.
    Si Yahoo echoue, repli automatique sur les donnees d'exemple.
    Issue #6 (Mael).
    """
    raise NotImplementedError

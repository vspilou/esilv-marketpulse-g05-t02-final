"""Normalisation : passage au format large, alignement des dates, controle qualite."""

import pandas as pd


def to_wide(long_df: pd.DataFrame) -> pd.DataFrame:
    """Passe du format long au format large.

    Entree : DataFrame long (date, ticker, adj_close).
    Sortie : index ``date`` (DatetimeIndex trie, sans doublon), une colonne par ticker,
    dans l'ordre indice, instrument A, instrument B.
    Issue #7 (Mael).
    """
    raise NotImplementedError


def align_series(wide_df: pd.DataFrame) -> pd.DataFrame:
    """Garde uniquement les dates ou les trois series ont une valeur.

    Entree : DataFrame large, eventuellement avec des valeurs manquantes.
    Sortie : DataFrame large sans aucune valeur manquante.
    Issue #7 (Mael).
    """
    raise NotImplementedError


def check_quality(wide_df: pd.DataFrame) -> list[str]:
    """Controle la qualite d'un tableau large.

    Sortie : liste de messages lisibles (serie vide, trop peu de dates, prix nul ou
    negatif, dates en double...). Liste vide si tout va bien.
    Issue #7 (Mael).
    """
    raise NotImplementedError

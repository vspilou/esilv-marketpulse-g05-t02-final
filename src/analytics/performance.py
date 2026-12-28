"""Calculs financiers sur un tableau large aligne (voir docs/DATA_CONTRACT.md).

Notations : P(t) cours ajuste au jour t, P(0) premier jour commun.
"""

import pandas as pd


def daily_returns(wide_df: pd.DataFrame) -> pd.DataFrame:
    """Rendements simples r(t) = P(t) / P(t-1) - 1, premiere ligne retiree.

    Issue #8 (Boris).
    """
    raise NotImplementedError


def cumulative_performance(wide_df: pd.DataFrame) -> pd.DataFrame:
    """Performance cumulee P(t) / P(0) - 1 ; vaut 0 le premier jour.

    Issue #8 (Boris).
    """
    raise NotImplementedError


def base_100(wide_df: pd.DataFrame) -> pd.DataFrame:
    """Courbes normalisees 100 x P(t) / P(0) ; valent 100 le premier jour.

    Issue #8 (Boris).
    """
    raise NotImplementedError


def relative_performance(wide_df: pd.DataFrame, benchmark: str) -> pd.DataFrame:
    """Ecart de performance cumulee de chaque instrument face a l'indice.

    Entree : tableau large aligne, nom de la colonne de l'indice.
    Sortie : une colonne par instrument (hors indice), en points de pourcentage.
    Issue #9 (Boris).
    """
    raise NotImplementedError


def summary_table(wide_df: pd.DataFrame, benchmark: str) -> pd.DataFrame:
    """Tableau des indicateurs : une ligne par serie.

    Colonnes attendues : performance cumulee (%), rendement journalier moyen (%),
    ecart face a l'indice (%, vide pour l'indice lui-meme).
    Issue #9 (Boris).
    """
    raise NotImplementedError

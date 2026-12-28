"""Acquisition des donnees : Yahoo Finance et fichier d'exemple hors ligne.

Les deux fonctions renvoient un tableau au format LONG (voir docs/DATA_CONTRACT.md) :
colonnes ``date``, ``ticker``, ``adj_close``.
"""

from datetime import date

import pandas as pd


def load_sample(path: str) -> pd.DataFrame:
    """Lit le fichier d'exemple hors ligne.

    Entree : chemin d'un CSV au format long (date, ticker, adj_close).
    Sortie : DataFrame long, ``date`` en type date, trie par ticker puis par date.
    Issue #5 (Mael).
    """
    raise NotImplementedError


def fetch_yahoo(tickers: list[str], start: date, end: date) -> pd.DataFrame:
    """Telecharge les clotures ajustees depuis Yahoo Finance.

    Entree : liste de tickers Yahoo, date de debut, date de fin.
    Sortie : DataFrame long (date, ticker, adj_close).
    Doit lever une erreur claire si Yahoo renvoie un tableau vide ou un ticker inconnu.
    Ne jamais appeler cette fonction dans les tests.
    Issue #6 (Mael).
    """
    raise NotImplementedError

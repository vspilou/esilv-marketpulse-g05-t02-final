"""Parametres du projet MarketPulse.

Les valeurs ci-dessous sont PROVISOIRES : elles reprennent l'exemple du cadrage
(NASDAQ, Microsoft, NVIDIA) et seront remplacees par le choix valide par le prof.
"""

from datetime import date

# Univers : un indice et deux instruments distincts (tickers Yahoo Finance).
INDEX = "^IXIC"  # NASDAQ Composite
INSTRUMENT_A = "MSFT"  # Microsoft
INSTRUMENT_B = "NVDA"  # NVIDIA

TICKERS = [INDEX, INSTRUMENT_A, INSTRUMENT_B]

NAMES = {
    INDEX: "NASDAQ Composite",
    INSTRUMENT_A: "Microsoft",
    INSTRUMENT_B: "NVIDIA",
}

# Periode fixe d'un an, pour que les resultats soient reproductibles.
START = date(2025, 12, 1)
END = date(2026, 12, 1)

# Frequence des observations.
INTERVAL = "1d"

# Donnees hors ligne utilisees par les tests et en secours.
SAMPLE_PATH = "data/sample/prices_sample.csv"

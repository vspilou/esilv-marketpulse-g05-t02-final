"""Dashboard Dash de MarketPulse.

Lancement prevu : ``python -m src.app.dashboard`` (puis scripts/run.sh, issue #12).
"""


def build_layout(prices, source_label: str):
    """Construit la page : titre, ligne source/periode/frequence, graphique base 100.

    Entree : tableau large aligne et libelle de la source.
    Sortie : composant Dash racine de la page.
    Issue #10 (Mayssa).
    """
    raise NotImplementedError


def main() -> None:
    """Charge les donnees, construit l'application Dash et lance le serveur.

    Issues #10 et #11 (Mayssa).
    """
    raise NotImplementedError


if __name__ == "__main__":
    main()

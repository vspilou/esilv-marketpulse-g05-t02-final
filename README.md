# MarketPulse : deux instruments face à leur indice

Application Python qui récupère, aligne et compare deux instruments financiers
et un indice de référence sur un an, puis affiche les résultats dans un
dashboard Dash.

Projet final du module Python, Git et Linux (ESILV A4, groupe G05, équipe T02).

- Cahier des charges : [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md)
- Contrat de données : [docs/DATA_CONTRACT.md](docs/DATA_CONTRACT.md)

## Univers

| Rôle | Nom | Ticker Yahoo |
|---|---|---|
| Indice | à compléter après validation | |
| Instrument A | à compléter après validation | |
| Instrument B | à compléter après validation | |

## Installation

```bash
git clone https://github.com/vspilou/esilv-marketpulse-g05-t02-final.git
cd esilv-marketpulse-g05-t02-final
python -m pip install -r requirements.txt
```

## Lancement

À compléter (issue #12).

## Tests et contrôles qualité

```bash
./scripts/check.sh
```

Lance `ruff check .`, `ruff format --check .` et `pytest -q`, comme la CI.
Les tests n'utilisent que des données locales : aucun accès réseau.

## Source des données

À compléter (issues #5 et #6).

## Hypothèses financières

À compléter (issue #14).

## Limites connues

À compléter (issue #13).

## Équipe

| Membre | GitHub | Rôle |
|---|---|---|
| Pierre-Lormel Riche | @vspilou | coordination, fondations, CI, version finale |
| Mael Tremblay | @MaelTremblay1 | couche données |
| Boris Danailov | @boris94300 | analytics et tests |
| Mayssa Bensaad | @Mayssa777 | dashboard et lancement |

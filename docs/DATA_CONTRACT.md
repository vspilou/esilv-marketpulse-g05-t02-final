# Contrat de données

Toutes les parties du projet échangent les deux formats ci-dessous. Une fonction
qui reçoit ou renvoie un tableau doit les respecter exactement.

## Format long (sortie des sources)

Une ligne par date et par ticker.

| Colonne | Type | Contenu |
|---|---|---|
| `date` | date | jour de cotation |
| `ticker` | texte | symbole Yahoo Finance, par exemple `^IXIC` |
| `adj_close` | décimal | cours de clôture ajusté |

Produit par : `load_sample`, `fetch_yahoo` (`src/data/sources.py`).

## Format large aligné (entrée des analytics et du dashboard)

- index : `DatetimeIndex` nommé `date`, trié par ordre croissant, sans doublon ;
- colonnes : une par ticker, dans l'ordre indice, instrument A, instrument B
  (voir `src/config.py`) ;
- valeurs : cours ajustés en décimal ;
- uniquement les dates communes aux trois séries : aucune valeur manquante.

Produit par : `align_series` (`src/data/prepare.py`) et `get_prices` (`src/data`).

## Définitions financières

P(t) : cours ajusté au jour t. P(0) : premier jour commun de la période affichée.

| Grandeur | Formule | Fonction |
|---|---|---|
| Rendement simple | P(t) / P(t-1) - 1 | `daily_returns` |
| Performance cumulée | P(t) / P(0) - 1 | `cumulative_performance` |
| Base 100 | 100 x P(t) / P(0) | `base_100` |
| Écart face à l'indice | perf. cumulée instrument - perf. cumulée indice | `relative_performance` |

Quand l'utilisateur change de période dans le dashboard, P(0) devient le premier
jour de la nouvelle fenêtre : la base 100 repart de 100.

## Gestion des dates manquantes

Un jour coté pour une série mais pas pour une autre (jour férié, suspension,
donnée absente) est retiré des trois séries. On compare donc toujours les trois
actifs sur exactement les mêmes dates.

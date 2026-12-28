# Cahier des charges initial

> **Proposition à valider par l'équipe et par le prof.** L'univers, la période et
> la question financière ci-dessous peuvent encore changer.

## 1. Équipe

| Champ | Valeur |
|---|---|
| Groupe et équipe | G05, T02 |
| Dépôt | <https://github.com/vspilou/esilv-marketpulse-g05-t02-final> (nom à confirmer avec le prof) |
| Référent | Pierre-Lormel Riche (@vspilou) |
| Date de rédaction | 28 décembre 2026 |
| Statut | proposition, en attente de validation |

| Membre | GitHub | Rôle |
|---|---|---|
| Pierre-Lormel Riche | @vspilou | coordination, fondations, CI, version finale |
| Mael Tremblay | @MaelTremblay1 | couche données |
| Boris Danailov | @boris94300 | analytics et tests |
| Mayssa Bensaad | @Mayssa777 | dashboard et lancement |

## 2. Question financière

Sur douze mois, Microsoft et NVIDIA ont-ils fait mieux que le NASDAQ, et lequel
s'en écarte le plus ?

Public visé : un étudiant ou un analyste qui veut comparer rapidement deux
grandes valeurs technologiques à leur marché.

## 3. Univers

| Rôle | Nom | Ticker Yahoo | Place de cotation | Lien avec l'indice |
|---|---|---|---|---|
| Indice | NASDAQ Composite | `^IXIC` | NASDAQ (États-Unis) | référence |
| Instrument A | Microsoft | `MSFT` | NASDAQ (États-Unis) | membre de l'indice |
| Instrument B | NVIDIA | `NVDA` | NASDAQ (États-Unis) | membre de l'indice |

Pourquoi ce choix :

- les deux entreprises sont technologiques, mais leurs activités diffèrent :
  logiciels et cloud pour Microsoft, processeurs graphiques pour NVIDIA ;
- les trois séries suivent le même calendrier de cotation et les cours sont en
  dollars, donc sans effet de change entre elles ;
- les données quotidiennes sont accessibles sur Yahoo Finance.

Apple (AAPL) est exclu par le cadrage.

## 4. Données

| Paramètre | Choix |
|---|---|
| Source | Yahoo Finance (bibliothèque `yfinance`) |
| Période | du 2025-12-01 au 2026-12-01, dates fixes pour la reproductibilité |
| Fréquence | quotidienne |
| Champ de prix | clôture ajustée (dividendes et divisions d'actions) |
| Dates manquantes | seules les dates communes aux trois séries sont gardées, sans interpolation |
| Données hors ligne | `data/sample/prices_sample.csv`, pour les tests et en secours, toujours affiché comme « données d'exemple » |

Le format des tableaux est décrit dans [DATA_CONTRACT.md](DATA_CONTRACT.md).

### Hypothèses et limites

- **Dividendes** : l'indice Yahoo est un indice de prix, hors dividendes, alors que
  la clôture ajustée des actions les inclut. L'écart face à l'indice est donc
  légèrement favorable aux actions. Le biais est faible ici, car les dividendes de
  Microsoft et de NVIDIA sont modestes.
- **Poids dans l'indice** : Microsoft et NVIDIA pèsent lourd dans le NASDAQ
  Composite. Leurs propres mouvements font donc bouger la référence, ce qui réduit
  l'écart mesuré.
- **Jours non cotés** : les week-ends et jours fériés sont absents des séries. Un
  jour manquant pour une seule série est retiré des trois.

## 5. Indicateurs et graphiques

Pour chaque série :

- performance cumulée sur la période (%) ;
- rendement journalier moyen (%) ;
- écart de performance face à l'indice, pour Microsoft et NVIDIA (points de pourcentage).

Graphique principal : les trois courbes en base 100 sur les mêmes dates.

Indicateurs facultatifs : aucun dans cette version, la priorité est le socle commun.

## 6. Page Dash prévue

```text
+----------------------------------------------------------------+
| MarketPulse : Microsoft et NVIDIA face au NASDAQ Composite     |
| Source : ... | Période : ... | Fréquence : quotidienne         |
+----------------------------------------------------------------+
| Période : [1 mois] [3 mois] [6 mois] [1 an]                    |
+----------------------------------------------------------------+
| Graphique : 3 courbes en base 100                              |
+----------------------------------------------------------------+
| Tableau des indicateurs (indice, Microsoft, NVIDIA)            |
+----------------------------------------------------------------+
| Message si les données sont incomplètes, absentes ou d'exemple |
+----------------------------------------------------------------+
```

Interaction : choix de la période (1 mois, 3 mois, 6 mois, 1 an). La base 100 et
les indicateurs sont recalculés au début de la fenêtre choisie.

## 7. Backlog

Les critères d'acceptation sont dans les [Issues du dépôt](https://github.com/vspilou/esilv-marketpulse-g05-t02-final/issues).

| Issue | Sujet | Développeur | Reviewer |
|---|---|---|---|
| #1 | Cahier des charges | Pierre | Mael |
| #2 | Dépôt et structure | Pierre | Boris |
| #3 | Config et contrat de données | Pierre | Mayssa |
| #4 | Intégration continue | Pierre | Mael |
| #5 | Données hors ligne | Mael | Boris |
| #6 | Source Yahoo et repli | Mael | Pierre |
| #7 | Format large, alignement, qualité | Mael | Boris |
| #8 | Rendements, performance cumulée, base 100 | Boris | Mael |
| #9 | Écarts face à l'indice, tableau des indicateurs | Boris | Mayssa |
| #10 | Page Dash et graphique | Mayssa | Pierre |
| #11 | Indicateurs, contrôle interactif, erreurs | Mayssa | Boris |
| #12 | Script de lancement et README utilisateur | Mayssa | Pierre |
| #13 | Vérification sur clone propre et tag v1.0.0 | Pierre | Mayssa |
| #14 | Test de bout en bout et hypothèses financières | Boris | Mael |

## 8. Lancement et tests

Commandes prévues, pour un terminal Linux ou un Codespace :

```bash
git clone https://github.com/vspilou/esilv-marketpulse-g05-t02-final.git
cd esilv-marketpulse-g05-t02-final
python -m pip install -r requirements.txt
./scripts/run.sh          # lance le dashboard (issue #12)
./scripts/check.sh        # Ruff et pytest (issue #4)
```

## 9. Risques, dépendances et exclusions

| Risque ou dépendance externe | Parade |
|---|---|
| Yahoo Finance indisponible ou limite de requêtes | repli sur les données d'exemple, affiché clairement |
| Dates différentes entre les séries | alignement sur les dates communes |
| Changement de comportement de `yfinance` | version figée dans `requirements.txt` |

Exclusions : pas de Bloomberg, pas de déploiement sur serveur, pas de Docker, pas de
conseil en investissement.

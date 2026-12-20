# Résultats d'exécution — syntropie-couts-ia

Exécutions réelles du 20 décembre 2026 (Python 3.12.3).

## Démonstration

```
$ python3 demo.py
Enregistrements              : 320
Coût total                   : 884.36 €
Coût par fournisseur         : Fournisseur A 121.92 €, Fournisseur B 384.72 €, Fournisseur C 377.72 €
Anomalies détectées          : ['C0107', 'C0189', 'C0244', 'C0298']
Alertes de plafond           : [('Fournisseur A', 61.92), ('Fournisseur C', 177.72)]
Routage                      : classification=applicable, code=signalee_non_appliquee, extraction=signalee_non_appliquee, redaction=signalee_non_appliquee, support=signalee_non_appliquee
Économie applicable (qualité préservée) : 153.06 €
Sorties : data/consommations.csv ; data/rapport.md ; data/rapport.html
```

Les 4 anomalies détectées sont exactement les 4 enregistrements semés par le générateur (jetons × 25). La simulation de routage rend 1 ligne « applicable » (classification, qualité 0,93 ≥ seuil 0,90) et 4 lignes « signalées, non appliquées » (rédaction 0,78 < 0,85 ; extraction 0,85 < 0,88 ; support 0,80 < 0,85 ; code 0,72 < 0,85).

## Tests

```
$ python3 -m unittest discover -s tests
Ran 7 tests in 0.007s
OK
```

7 tests : coût unitaire exact sur un enregistrement calculé à la main, déterminisme de la génération, cohérence des agrégats (somme par tâche = somme par modèle = total), retrouvaille exacte des 4 anomalies semées, dépassements de plafond des Fournisseurs A et C (B conforme), routage de la classification applicable avec économie positive, et signalement sans application des 4 routages dégradants.

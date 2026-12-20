# Contrôle des dépenses d'IA — janvier 2027 (données fictives)

**Coût total : 884.36 €**

## Coût par type de tâche

- classification : 203.80 €
- code : 125.26 €
- extraction : 159.82 €
- redaction : 134.74 €
- support : 260.74 €

## Coût par modèle

- premium-3 : 377.72 €
- rapide-1 : 121.92 €
- standard-2 : 384.72 €

## Anomalies de consommation (4)

- C0107 (redaction, rapide-1) : 14.41 € contre 0.64 € de médiane du groupe
- C0189 (classification, standard-2) : 45.34 € contre 2.01 € de médiane du groupe
- C0244 (support, standard-2) : 69.04 € contre 2.51 € de médiane du groupe
- C0298 (redaction, rapide-1) : 12.76 € contre 0.64 € de médiane du groupe

## Plafonds budgétaires — alertes (2)

- Fournisseur A : 121.92 € dépensés, plafond 60.00 €, dépassement 61.92 €
- Fournisseur C : 377.72 € dépensés, plafond 200.00 €, dépassement 177.72 €

## Simulation de routage vers le modèle le moins cher

Un routage qui dégrade le score qualité de référence d'un type de tâche est signalé et n'est pas appliqué.

- classification : économie 153.06 €, qualité si routé 0.93 (seuil 0.9) → applicable
- code : économie 96.40 €, qualité si routé 0.72 (seuil 0.85) → signalee_non_appliquee
- extraction : économie 114.13 €, qualité si routé 0.85 (seuil 0.88) → signalee_non_appliquee
- redaction : économie 74.60 €, qualité si routé 0.78 (seuil 0.85) → signalee_non_appliquee
- support : économie 202.89 €, qualité si routé 0.8 (seuil 0.85) → signalee_non_appliquee

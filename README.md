# syntropie-couts-ia — contrôle automatisé des dépenses d'IA

*Un projet du laboratoire public de [Syntropie](https://syntropie.netlify.app), agence de production et d'ingénierie culturelle — Paris.*
*Contact : syntropie.art@gmail.com · GitHub : [Syntropie-art-et-technologie](https://github.com/Syntropie-art-et-technologie)*

---

## Français

### Ce que démontre ce projet

La méthode **G03 — Contrôle automatisé des dépenses d'IA** de la banque « Automatisation 2027 » de Syntropie (dossier Sintropia > IA, 03 Offres et commercial) : un tableau de bord de compréhension et de maîtrise des coûts des modèles et des agents, pour les organisations qui consomment plusieurs fournisseurs d'IA. Prix de la méthode — estimation : diagnostic 1 000–2 000 € HT, installation 1 500–3 500 € HT, suivi 250–600 € HT/mois (à valider avant usage externe).

Le démonstrateur traite **320 enregistrements de consommation fictifs** d'un mois (janvier 2027), répartis sur 5 types de tâches et 3 modèles de 3 fournisseurs inventés, et produit :

- le **coût par tâche et par modèle**, et le coût total du mois (884,36 € sur la démonstration) ;
- la **détection des anomalies de consommation** : coût supérieur à 5 fois la médiane de son groupe (type de tâche × modèle) — les 4 anomalies semées dans le jeu (jetons multipliés par 25) sont retrouvées exactement, sans faux positif ;
- les **plafonds budgétaires par fournisseur avec alertes** : sur la démonstration, le Fournisseur A (121,92 € pour un plafond de 60 €) et le Fournisseur C (377,72 € pour 200 €) dépassent, le Fournisseur B reste sous son plafond ;
- une **simulation de routage** vers le modèle le moins cher, **sous contrôle qualité** ;
- des **rapports Markdown et HTML**.

### Le garde-fou qualité du routage

C'est la vigilance nommée par la méthode G03 : contrôler la qualité fonctionnelle après chaque optimisation. La simulation calcule, par type de tâche, l'économie d'un routage vers le modèle le moins cher et le score qualité résultant, comparé au seuil de référence du type. Si le score passe sous le seuil, la ligne est **« signalée, non appliquée »** : l'économie est chiffrée, le routage est refusé, et la décision reste documentée pour un humain. Sur la démonstration, seule la classification est « applicable » (153,06 € d'économie à qualité préservée) ; rédaction, extraction, support et code sont signalés — leurs économies apparentes dégraderaient la qualité de référence.

### Écarts assumés

- Fournisseurs, modèles, prix et scores qualité sont fictifs et figés ; la version installée lit les tarifs réels des fournisseurs du client et des scores mesurés par ses propres campagnes d'évaluation (voir le laboratoire : ai-evaluation-lab).
- Détection d'anomalies par médiane de groupe, robuste et explicable ; des méthodes statistiques plus fines se branchent sur la même sortie.
- La simulation de routage compare au seul modèle le moins cher ; une version installée optimise le routage tâche par tâche entre tous les modèles sous le même garde-fou.

### Architecture

```
syntropie-couts-ia/
├── couts/
│   ├── modele.py    # référentiel : modèles, prix, qualité, seuils, plafonds
│   ├── generate.py  # 320 consommations fictives déterministes, 4 anomalies semées
│   └── analyse.py   # agrégats, anomalies, plafonds, simulation de routage
├── demo.py          # contrôle complet + rapports Markdown et HTML
├── data/            # consommations.csv, rapport.md, rapport.html
└── tests/           # tests unitaires (unittest, bibliothèque standard)
```

### Utilisation

Aucune dépendance (Python 3.10+) :

```bash
python3 demo.py
python3 -m unittest discover -s tests -v
```

Résultats d'exécution réels : voir [RESULTATS.md](RESULTATS.md).

---

## English

**Automated AI cost control (Syntropie method G03).** Over 320 fictional consumption records (5 task types, 3 models, 3 invented providers): cost per task and per model, anomaly detection (cost above 5× the median of its task×model group — the 4 planted anomalies are found exactly), per-provider budget ceilings with alerts, and a cheapest-model routing simulation under a quality guardrail: any routing that would push a task type below its reference quality score is **flagged, never silently applied** (only classification routes cleanly in the demo, €153.06 saved). Markdown and HTML reports. Real run results in [RESULTATS.md](RESULTATS.md).

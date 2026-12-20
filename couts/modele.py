"""Référentiel fictif : modèles, prix, scores qualité de référence, plafonds.

Fournisseurs, modèles et prix sont inventés pour la démonstration.
Prix en euros par tranche de 1 000 jetons. Les scores qualité sont des scores
de référence internes (campagne d'évaluation figée) : ils servent de garde-fou
au routage — un routage qui fait passer un type de tâche sous son seuil de
qualité de référence est signalé, jamais appliqué.
"""

MODELES = {
    "rapide-1": {"fournisseur": "Fournisseur A", "prix_entree": 0.20, "prix_sortie": 0.60},
    "standard-2": {"fournisseur": "Fournisseur B", "prix_entree": 0.80, "prix_sortie": 2.40},
    "premium-3": {"fournisseur": "Fournisseur C", "prix_entree": 3.00, "prix_sortie": 9.00},
}

# Score qualité de référence par (type de tâche, modèle), entre 0 et 1.
QUALITE = {
    "classification": {"rapide-1": 0.93, "standard-2": 0.95, "premium-3": 0.96},
    "redaction": {"rapide-1": 0.78, "standard-2": 0.88, "premium-3": 0.94},
    "extraction": {"rapide-1": 0.85, "standard-2": 0.92, "premium-3": 0.95},
    "support": {"rapide-1": 0.80, "standard-2": 0.90, "premium-3": 0.93},
    "code": {"rapide-1": 0.72, "standard-2": 0.86, "premium-3": 0.95},
}

# Seuil minimal de qualité par type de tâche : en dessous, le routage est refusé.
SEUILS_QUALITE = {
    "classification": 0.90,
    "redaction": 0.85,
    "extraction": 0.88,
    "support": 0.85,
    "code": 0.85,
}

# Plafonds budgétaires mensuels par fournisseur (euros).
PLAFONDS = {
    "Fournisseur A": 60.0,
    "Fournisseur B": 400.0,
    "Fournisseur C": 200.0,
}

MODELE_MOINS_CHER = "rapide-1"


def cout_enregistrement(enreg):
    m = MODELES[enreg["modele"]]
    return (enreg["jetons_entree"] * m["prix_entree"]
            + enreg["jetons_sortie"] * m["prix_sortie"]) / 1000.0

"""Génération déterministe des consommations fictives de janvier 2027.

Graine fixe : le jeu est entièrement reproductible. Quatre enregistrements
anormaux sont semés (jetons multipliés par 25, identifiants listés dans
ANOMALIES) : la détection doit les retrouver exactement.
"""

import random

TYPES_TACHES = ["classification", "redaction", "extraction", "support", "code"]
MIX = [("rapide-1", 0.50), ("standard-2", 0.35), ("premium-3", 0.15)]
ANOMALIES = ["C0107", "C0189", "C0244", "C0298"]


def _choisir_modele(rng):
    r = rng.random()
    cumul = 0.0
    for modele, poids in MIX:
        cumul += poids
        if r <= cumul:
            return modele
    return MIX[-1][0]


def generer(graine=42, nombre=320):
    rng = random.Random(graine)
    enregs = []
    for i in range(1, nombre + 1):
        type_tache = rng.choice(TYPES_TACHES)
        modele = _choisir_modele(rng)
        jetons_entree = rng.randint(400, 2400)
        jetons_sortie = rng.randint(100, 900)
        if f"C{i:04d}" in ANOMALIES:
            jetons_entree *= 25
            jetons_sortie *= 25
        enregs.append({
            "id": f"C{i:04d}",
            "jour": rng.randint(1, 31),
            "type_tache": type_tache,
            "modele": modele,
            "jetons_entree": jetons_entree,
            "jetons_sortie": jetons_sortie,
        })
    return enregs

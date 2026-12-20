"""Analyse des consommations : coûts, anomalies, plafonds, routage contrôlé."""

import statistics
from collections import defaultdict

from .modele import (MODELE_MOINS_CHER, MODELES, PLAFONDS, QUALITE,
                     SEUILS_QUALITE, cout_enregistrement)


def agreger(enregs):
    par_tache = defaultdict(float)
    par_modele = defaultdict(float)
    par_fournisseur = defaultdict(float)
    total = 0.0
    for e in enregs:
        c = cout_enregistrement(e)
        total += c
        par_tache[e["type_tache"]] += c
        par_modele[e["modele"]] += c
        par_fournisseur[MODELES[e["modele"]]["fournisseur"]] += c
    return {"total": total, "par_tache": dict(par_tache),
            "par_modele": dict(par_modele), "par_fournisseur": dict(par_fournisseur)}


def detecter_anomalies(enregs, facteur=5.0):
    """Coût supérieur à `facteur` fois la médiane de son groupe (tâche, modèle)."""
    groupes = defaultdict(list)
    for e in enregs:
        groupes[(e["type_tache"], e["modele"])].append(e)
    anomalies = []
    for groupe, membres in groupes.items():
        mediane = statistics.median(cout_enregistrement(e) for e in membres)
        for e in membres:
            c = cout_enregistrement(e)
            if c > facteur * mediane:
                anomalies.append({"id": e["id"], "type_tache": e["type_tache"],
                                  "modele": e["modele"], "cout": round(c, 2),
                                  "mediane_groupe": round(mediane, 2)})
    return sorted(anomalies, key=lambda a: a["id"])


def controler_plafonds(agregats):
    alertes = []
    for fournisseur, plafond in PLAFONDS.items():
        depense = agregats["par_fournisseur"].get(fournisseur, 0.0)
        if depense > plafond:
            alertes.append({"fournisseur": fournisseur,
                            "depense": round(depense, 2),
                            "plafond": plafond,
                            "depassement": round(depense - plafond, 2)})
    return alertes


def simuler_routage(enregs):
    """Simulation : tout router vers le modèle le moins cher, sous contrôle qualité.

    Pour chaque type de tâche, la simulation calcule l'économie et le score
    qualité résultant. Si ce score passe sous le seuil de référence du type,
    la ligne est « signalee_non_appliquee » : l'économie existe, le routage
    est refusé. La simulation ne modifie rien ; elle produit une décision
    documentée pour un humain.
    """
    lignes = []
    for type_tache in sorted({e["type_tache"] for e in enregs}):
        membres = [e for e in enregs if e["type_tache"] == type_tache]
        cout_actuel = sum(cout_enregistrement(e) for e in membres)
        cout_route = 0.0
        for e in membres:
            copie = dict(e, modele=MODELE_MOINS_CHER)
            cout_route += cout_enregistrement(copie)
        qualite_routee = QUALITE[type_tache][MODELE_MOINS_CHER]
        seuil = SEUILS_QUALITE[type_tache]
        degrade = qualite_routee < seuil
        lignes.append({
            "type_tache": type_tache,
            "cout_actuel": round(cout_actuel, 2),
            "cout_si_route": round(cout_route, 2),
            "economie": round(cout_actuel - cout_route, 2),
            "qualite_si_route": qualite_routee,
            "seuil_qualite": seuil,
            "statut": "signalee_non_appliquee" if degrade else "applicable",
        })
    return lignes

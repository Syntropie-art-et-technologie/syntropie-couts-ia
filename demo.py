"""Démonstration : contrôle complet des dépenses d'IA de janvier 2027 (fictif).

Écrit dans data/ : consommations.csv, rapport.md, rapport.html.
"""

import csv
import html
import os

from couts.analyse import (agreger, controler_plafonds, detecter_anomalies,
                           simuler_routage)
from couts.generate import generer
from couts.modele import cout_enregistrement

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, "data")


def construire_rapport(agregats, anomalies, alertes, routage):
    lignes = ["# Contrôle des dépenses d'IA — janvier 2027 (données fictives)", ""]
    lignes.append(f"**Coût total : {agregats['total']:.2f} €**")
    lignes += ["", "## Coût par type de tâche", ""]
    for tache, cout in sorted(agregats["par_tache"].items()):
        lignes.append(f"- {tache} : {cout:.2f} €")
    lignes += ["", "## Coût par modèle", ""]
    for modele, cout in sorted(agregats["par_modele"].items()):
        lignes.append(f"- {modele} : {cout:.2f} €")
    lignes += ["", f"## Anomalies de consommation ({len(anomalies)})", ""]
    for a in anomalies:
        lignes.append(f"- {a['id']} ({a['type_tache']}, {a['modele']}) : "
                      f"{a['cout']:.2f} € contre {a['mediane_groupe']:.2f} € de médiane du groupe")
    lignes += ["", f"## Plafonds budgétaires — alertes ({len(alertes)})", ""]
    if alertes:
        for a in alertes:
            lignes.append(f"- {a['fournisseur']} : {a['depense']:.2f} € dépensés, "
                          f"plafond {a['plafond']:.2f} €, dépassement {a['depassement']:.2f} €")
    else:
        lignes.append("- Aucun dépassement.")
    lignes += ["", "## Simulation de routage vers le modèle le moins cher", "",
               "Un routage qui dégrade le score qualité de référence d'un type de "
               "tâche est signalé et n'est pas appliqué.", ""]
    for r in routage:
        lignes.append(f"- {r['type_tache']} : économie {r['economie']:.2f} €, "
                      f"qualité si routé {r['qualite_si_route']} (seuil {r['seuil_qualite']}) "
                      f"→ {r['statut']}")
    return "\n".join(lignes) + "\n"


def construire_html(rapport_md, agregats):
    corps = html.escape(rapport_md).replace("\n", "<br>\n")
    return ("<!DOCTYPE html>\n<html lang=\"fr\">\n<head><meta charset=\"utf-8\">"
            f"<title>Contrôle des dépenses d'IA — {agregats['total']:.2f} €</title></head>\n"
            f"<body><h1>Contrôle des dépenses d'IA — janvier 2027 (données fictives)</h1>\n"
            f"<p>{corps}</p>\n</body>\n</html>\n")


def main():
    os.makedirs(DATA, exist_ok=True)
    enregs = generer()
    agregats = agreger(enregs)
    anomalies = detecter_anomalies(enregs)
    alertes = controler_plafonds(agregats)
    routage = simuler_routage(enregs)

    with open(os.path.join(DATA, "consommations.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "jour", "type_tache", "modele", "jetons_entree", "jetons_sortie", "cout_eur"])
        for e in enregs:
            w.writerow([e["id"], e["jour"], e["type_tache"], e["modele"],
                        e["jetons_entree"], e["jetons_sortie"],
                        f"{cout_enregistrement(e):.4f}"])

    rapport = construire_rapport(agregats, anomalies, alertes, routage)
    with open(os.path.join(DATA, "rapport.md"), "w", encoding="utf-8") as f:
        f.write(rapport)
    with open(os.path.join(DATA, "rapport.html"), "w", encoding="utf-8") as f:
        f.write(construire_html(rapport, agregats))

    print(f"Enregistrements              : {len(enregs)}")
    print(f"Coût total                   : {agregats['total']:.2f} €")
    print(f"Coût par fournisseur         : "
          + ", ".join(f"{k} {v:.2f} €" for k, v in sorted(agregats['par_fournisseur'].items())))
    print(f"Anomalies détectées          : {[a['id'] for a in anomalies]}")
    print(f"Alertes de plafond           : "
          f"{[(a['fournisseur'], a['depassement']) for a in alertes]}")
    print("Routage                      : "
          + ", ".join(f"{r['type_tache']}={r['statut']}" for r in routage))
    economie_applicable = sum(r["economie"] for r in routage if r["statut"] == "applicable")
    print(f"Économie applicable (qualité préservée) : {economie_applicable:.2f} €")
    print("Sorties : data/consommations.csv ; data/rapport.md ; data/rapport.html")


if __name__ == "__main__":
    main()

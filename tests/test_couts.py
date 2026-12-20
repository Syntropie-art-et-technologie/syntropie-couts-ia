import unittest

from couts.analyse import (agreger, controler_plafonds, detecter_anomalies,
                           simuler_routage)
from couts.generate import ANOMALIES, generer
from couts.modele import cout_enregistrement


class TestCouts(unittest.TestCase):
    def test_cout_unitaire_exact(self):
        enreg = {"modele": "standard-2", "jetons_entree": 1000, "jetons_sortie": 500}
        # (1000 × 0,80 + 500 × 2,40) / 1000 = 2,00 €
        self.assertAlmostEqual(cout_enregistrement(enreg), 2.00)

    def test_determinisme(self):
        self.assertEqual(generer(), generer())


class TestAnalyse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.enregs = generer()
        cls.agregats = agreger(cls.enregs)

    def test_coherence_des_agregats(self):
        somme_taches = sum(self.agregats["par_tache"].values())
        somme_modeles = sum(self.agregats["par_modele"].values())
        self.assertAlmostEqual(somme_taches, self.agregats["total"], places=6)
        self.assertAlmostEqual(somme_modeles, self.agregats["total"], places=6)

    def test_anomalies_semees_retrouvees_exactement(self):
        trouvees = [a["id"] for a in detecter_anomalies(self.enregs)]
        self.assertEqual(trouvees, ANOMALIES)

    def test_plafonds(self):
        alertes = {a["fournisseur"] for a in controler_plafonds(self.agregats)}
        # A (121,92 € > 60 €) et C (377,72 € > 200 €) dépassent ; B reste sous 400 €.
        self.assertEqual(alertes, {"Fournisseur A", "Fournisseur C"})


class TestRoutage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.routage = {r["type_tache"]: r for r in simuler_routage(generer())}

    def test_classification_applicable(self):
        r = self.routage["classification"]
        self.assertEqual(r["statut"], "applicable")
        self.assertGreater(r["economie"], 0)

    def test_degradations_signalees_jamais_appliquees(self):
        for tache in ("redaction", "extraction", "support", "code"):
            r = self.routage[tache]
            self.assertEqual(r["statut"], "signalee_non_appliquee")
            self.assertLess(r["qualite_si_route"], r["seuil_qualite"])
            # L'économie existe mais reste une simulation refusée.
            self.assertGreater(r["economie"], 0)


if __name__ == "__main__":
    unittest.main()

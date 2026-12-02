import os
import tempfile
import unittest
from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


class TestCsvReader(unittest.TestCase):
    def creer_csv_temporaire(self, contenu: str) -> str:
        fd, chemin = tempfile.mkstemp(suffix=".csv", text=True)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(contenu)
        self.addCleanup(lambda: os.path.exists(chemin) and os.remove(chemin))
        return chemin

    def test_csv_valide_trois_articles(self):
        contenu = (
            "id;nom;prix\n"
            "1;Cahier;2.50\n"
            "\n"
            "2;Stylo;1.20\n"
            "3;Sac à dos;45.00\n"
        )
        chemin = self.creer_csv_temporaire(contenu)
        resultat = charger_csv(chemin)

        self.assertEqual(len(resultat), 3)
        self.assertEqual(resultat[0], {"id": "1", "nom": "Cahier", "prix": 2.50})
        self.assertEqual(resultat[2]["prix"], 45.00)

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("chemin_qui_nexiste_pas_12345.csv")

    def test_prix_non_numerique(self):
        contenu = "1;Article Test;abc\n"
        chemin = self.creer_csv_temporaire(contenu)
        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)

    def test_prix_negatif_ou_nul(self):
        contenu = "1;Article Gratuit;-15.50\n"
        chemin = self.creer_csv_temporaire(contenu)
        with self.assertRaises(PrixNegatifException):
            charger_csv(chemin)

    def test_colonnes_manquantes(self):
        contenu = "1;SeulementDeuxColonnes\n"
        chemin = self.creer_csv_temporaire(contenu)
        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)


if __name__ == "__main__":
    unittest.main()
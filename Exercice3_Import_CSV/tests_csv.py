import unittest
import os

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


class TestCsvReader(unittest.TestCase):

    def setUp(self):
        # Creer un fichier CSV temporaire pour les tests
        self.fichier = "test_articles.csv"

    def tearDown(self):
        # Supprimer le fichier apres chaque test
        if os.path.exists(self.fichier):
            os.remove(self.fichier)

    def creer_csv(self, contenu):
        with open(self.fichier, "w", encoding="utf-8") as f:
            f.write(contenu)

    # Test 1 : CSV valide
    def test_csv_valide(self):
        self.creer_csv(
            "id;nom;prix\n"
            "A001;Clavier;150\n"
            "A002;Souris;80\n"
            "A003;Ecran;1200\n"
        )

        articles = charger_csv(self.fichier)

        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0]["nom"], "Clavier")
        self.assertEqual(articles[0]["prix"], 150.0)

    # Test 2 : fichier absent
    def test_fichier_introuvable(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("fichier_inexistant.csv")

    # Test 3 : prix non numerique
    def test_prix_non_numerique(self):
        self.creer_csv(
            "id;nom;prix\n"
            "A001;Clavier;abc\n"
        )

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.fichier)

    # Test 4 : prix negatif
    def test_prix_negatif(self):
        self.creer_csv(
            "id;nom;prix\n"
            "A001;Clavier;-50\n"
        )

        with self.assertRaises(PrixNegatifException):
            charger_csv(self.fichier)

    # Test 5 : nombre de colonnes incorrect
    def test_ligne_invalide(self):
        self.creer_csv(
            "id;nom;prix\n"
            "A001;Clavier\n"
        )

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.fichier)


if __name__ == "__main__":
    unittest.main()
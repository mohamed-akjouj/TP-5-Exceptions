import logging

from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


# Configuration du logger
logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    try:
        articles = charger_csv("articles.csv")

        print("Importation reussie !")

        for article in articles:
            print(article)

    except FichierIntrouvableException as e:
        print("Erreur :", e)
        logging.exception("Fichier introuvable")

    except PrixNegatifException as e:
        print("Erreur :", e)
        logging.exception("Prix invalide")

    except LigneInvalideException as e:
        print("Erreur :", e)
        logging.exception("Ligne CSV invalide")

    except CsvException as e:
        print("Erreur CSV :", e)
        logging.exception("Erreur CSV")


if __name__ == "__main__":
    main()
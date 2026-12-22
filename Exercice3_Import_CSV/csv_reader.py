import csv


# 1. Exception generale
class CsvException(Exception):
    def __init__(self, message):
        super().__init__(message)


# 2. Exceptions specialisees
class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


# 3. Fonction de lecture du fichier CSV
def charger_csv(chemin):

    articles = []

    try:
        with open(chemin, "r", encoding="utf-8-sig", newline="") as fichier:

            lecteur = csv.reader(fichier, delimiter=";")

            # Lire l'en-tete
            entete = next(lecteur, None)

            if entete != ["id", "nom", "prix"]:
                raise LigneInvalideException(
                    "L'en-tete du fichier CSV est invalide."
                )

            # Parcourir les lignes
            for numero, ligne in enumerate(lecteur, start=2):

                # Ignorer les lignes vides
                if not ligne or all(val.strip() == "" for val in ligne):
                    continue

                # Verifier le nombre de colonnes
                if len(ligne) != 3:
                    raise LigneInvalideException(
                        f"Ligne {numero} : 3 colonnes sont attendues."
                    )

                id_article, nom, prix = [val.strip() for val in ligne]

                # Verifier les champs obligatoires
                if not id_article or not nom:
                    raise LigneInvalideException(
                        f"Ligne {numero} : ID ou nom manquant."
                    )

                # Convertir le prix en float
                try:
                    prix = float(prix)
                except ValueError:
                    raise LigneInvalideException(
                        f"Ligne {numero} : le prix doit etre numerique."
                    )

                # Verifier que le prix est positif
                if prix <= 0:
                    raise PrixNegatifException(
                        f"Ligne {numero} : le prix doit etre superieur a zero."
                    )

                # Ajouter l'article dans la liste
                article = {
                    "id": id_article,
                    "nom": nom,
                    "prix": prix
                }

                articles.append(article)

    except FileNotFoundError:
        raise FichierIntrouvableException(
            f"Fichier introuvable : {chemin}"
        )

    return articles
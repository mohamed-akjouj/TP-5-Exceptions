
# 1. Exception generale
class ReservationException(Exception):
    def __init__(self, message):
        super().__init__(message)


# 2. Exceptions specialisees
class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


# 3. Classe Evenement
class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

    # Methode de reservation
    def reserver(self, nom_client, nb_places):

        if not nom_client.strip():
            raise NomClientInvalideException(
                "Nom du client requis."
            )

        if nb_places <= 0:
            raise NombreInvalideException(
                "Nombre de places invalide."
            )

        if self.places_reservees + nb_places > self.capacite:
            raise CapaciteDepasseeException(
                "Capacite depassee."
            )

        self.places_reservees += nb_places

        print(f"Reservation confirmee pour {nom_client} ({nb_places} places).")

    # Methode d'affichage
    def afficher(self):
        print(f"Evenement: {self.nom} - {self.places_reservees}/{self.capacite} places reservees")


# 4. Programme principal
try:
    event = Evenement("Concert", 5)

    event.reserver("Mohamed", 2)
    event.reserver("Sara", 2)

    event.afficher()

    event.reserver("Ali", 3)

except ReservationException as e:
    print("Erreur:", e)

import logging
import uuid
from collections import deque

logging.basicConfig(
    filename="reservations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


class ReservationException(Exception):
    def __init__(self, message: str):
        super().__init__(message)


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


class Evenement:
    def __init__(self, nom: str, capacite: int):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self.reservations = []
        self.file_attente = deque()

    def reserver(self, nom_client: str, nb_places: int, accepter_file_attente: bool = False) -> str:
        try:
            if not nom_client or not nom_client.strip():
                raise NomClientInvalideException("Nom du client requis.")
            if nb_places <= 0:
                raise NombreInvalideException("Nombre de places invalide.")

            id_client = str(uuid.uuid4())[:8].upper()

            if self.places_reservees + nb_places > self.capacite:
                if accepter_file_attente:
                    self.file_attente.append({"id": id_client, "client": nom_client, "places": nb_places})
                    msg = f"Capacité atteinte : {nom_client} (ID: {id_client}) placé en file d'attente ({nb_places} places)."
                    logging.info(msg)
                    print(msg)
                    return id_client
                raise CapaciteDepasseeException("Capacité dépassée.")

            self.places_reservees += nb_places
            self.reservations.append({"id": id_client, "client": nom_client, "places": nb_places})
            msg = f"Réservation confirmée pour {nom_client} [ID: {id_client}] ({nb_places} places)."
            logging.info(msg)
            print(msg)
            return id_client

        except ReservationException as e:
            logging.warning(f"Échec réservation ({nom_client}, {nb_places} places) : {e}")
            raise

    def afficher(self):
        print(f"Événement: {self.nom} — {self.places_reservees}/{self.capacite} places réservées (En attente: {len(self.file_attente)})")


if __name__ == "__main__":
    event = Evenement("Concert", 5)

    try:
        event.reserver("", 2)
    except ReservationException as e:
        print("Erreur:", e)

    event.reserver("Yassine", 4)
    try:
        event.reserver("Omar", 3)
    except CapaciteDepasseeException as e:
        print("Erreur:", e)
        event.reserver("Omar", 3, accepter_file_attente=True)

    event.afficher()
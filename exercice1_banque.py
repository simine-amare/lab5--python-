import logging

# Configuration du logger pour enregistrer les erreurs dans un fichier
logging.basicConfig(
    filename="banque_erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


class TransactionException(Exception):
    """Exception de base pour toutes les erreurs liées aux transactions bancaires."""
    def __init__(self, message: str):
        super().__init__(message)
        logging.error(f"[{self.__class__.__name__}] {message}")


class SoldeInsuffisantException(TransactionException):
    pass


class MontantNegatifException(TransactionException):
    pass


class CompteBancaire:
    def __init__(self, nom: str, solde: float = 0.0):
        if solde < 0:
            raise MontantNegatifException("Le solde initial ne peut pas être négatif.")
        self.nom = nom
        self.solde = float(solde)

    def deposer(self, montant: float):
        if montant <= 0:
            raise MontantNegatifException(f"Dépôt invalide ({montant}€) : le montant doit être strictement positif.")
        self.solde += montant

    def retirer(self, montant: float):
        if montant <= 0:
            raise MontantNegatifException(f"Retrait invalide ({montant}€) : le montant doit être strictement positif.")
        if montant > self.solde:
            raise SoldeInsuffisantException(f"Solde insuffisant ({self.solde}€) pour retirer {montant}€.")
        self.solde -= montant

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde}€")


if __name__ == "__main__":
    compte = CompteBancaire("Alice", 100)
    compte.afficher()

    for action in [lambda: compte.retirer(150), lambda: compte.deposer(-20)]:
        try:
            action()
        except TransactionException as e:
            print("Erreur:", e)
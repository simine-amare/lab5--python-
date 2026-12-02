import os
import logging

logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


class CsvException(Exception):
    """Exception de base pour le traitement des fichiers CSV."""
    pass


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin: str) -> list[dict]:
    """
    Lit un fichier CSV (format id;nom;prix) et retourne une liste de dictionnaires.
    Ignore les lignes vides et lève des exceptions métier en cas d'anomalie.
    """
    if not os.path.isfile(chemin):
        msg = f"Le fichier '{chemin}' est introuvable."
        logging.error(msg)
        raise FichierIntrouvableException(msg)

    articles = []

    with open(chemin, mode="r", encoding="utf-8") as fichier:
        for num_ligne, ligne in enumerate(fichier, start=1):
            ligne_propre = ligne.strip()

            # Ignorer les lignes vides
            if not ligne_propre:
                continue

            colonnes = ligne_propre.split(";")

            # Ignorer un éventuel en-tête standard
            if num_ligne == 1 and colonnes[0].lower() == "id":
                continue

            if len(colonnes) != 3:
                msg = f"Ligne {num_ligne} invalide : 3 colonnes attendues, {len(colonnes)} trouvée(s) ('{ligne_propre}')."
                logging.error(msg)
                raise LigneInvalideException(msg)

            id_art, nom_art, prix_str = [col.strip() for col in colonnes]

            if not id_art or not nom_art:
                msg = f"Ligne {num_ligne} invalide : l'identifiant ou le nom est vide."
                logging.error(msg)
                raise LigneInvalideException(msg)

            try:
                prix = float(prix_str)
            except ValueError:
                msg = f"Ligne {num_ligne} invalide : le prix '{prix_str}' n'est pas numérique."
                logging.error(msg)
                raise LigneInvalideException(msg)

            if prix <= 0:
                msg = f"Ligne {num_ligne} invalide : le prix ({prix}) doit être strictement positif."
                logging.error(msg)
                raise PrixNegatifException(msg)

            articles.append({
                "id": id_art,
                "nom": nom_art,
                "prix": prix
            })

    return articles
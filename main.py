from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
    CsvException
)


def executer_import(chemin_fichier: str):
    print(f"\n--- Importation de '{chemin_fichier}' ---")
    try:
        articles = charger_csv(chemin_fichier)
        print(f"Succès : {len(articles)} article(s) importé(s).")
        for art in articles:
            print(f"  • [{art['id']}] {art['nom']} : {art['prix']:.2f} €")
    except FichierIntrouvableException as e:
        print(f"[Erreur Fichier] {e}")
    except PrixNegatifException as e:
        print(f"[Erreur Tarif] {e}")
    except LigneInvalideException as e:
        print(f"[Erreur Format] {e}")
    except CsvException as e:
        print(f"[Erreur CSV] {e}")


if __name__ == "__main__":
    # Création rapide d'un fichier d'exemple valide pour démonstration
    with open("articles_valides.csv", "w", encoding="utf-8") as f:
        f.write("id;nom;prix\n")
        f.write("A01;Clavier Mécanique;89.99\n\n")
        f.write("A02;Souris Sans Fil;35.50\n")
        f.write("A03;Écran 24 pouces;179.00\n")

    executer_import("articles_valides.csv")
    executer_import("fichier_inexistant.csv")
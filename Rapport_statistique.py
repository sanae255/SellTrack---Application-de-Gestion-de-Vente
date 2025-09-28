import csv
import os

def exporter_rapport_ventes(factures, nom_fichier="rapport_ventes.csv"):
    file_exists =os.path.isfile("rapport_ventes.csv")
    with open(nom_fichier, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Client", "Produit", "Quantite", "Prix", "Date"])
        for facture in factures:
            for commande in facture.list_commands:
                writer.writerow([
                    facture.client,
                    commande.produit.nom,
                    commande.quantite,
                    commande.produit.get_prix(),
                    facture.date
                ])

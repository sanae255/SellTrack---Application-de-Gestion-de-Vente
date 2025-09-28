import json
def sauvegarder_donnees(data, nom_fichier="data.json"):
    with open(nom_fichier, "w") as f:
        json.dump(data,f)

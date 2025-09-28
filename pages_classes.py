from abc import ABC,abstractmethod
from base_donner import *
import re
class Produit(ABC):
    def __init__(self,nom,prix,stock,reference):
        if Produit.valider_reference(reference):
            self.nom=nom
            self.__prix=prix
            self.__stock=stock
            self.reference=reference
        else:
            raise ValueError("Référence produit invalide!!")
    def get_prix(self):
        return self.__prix
    def get_stock(self):
        return self.__stock
    def set_prix(self,newPrix):
        self.__prix=newPrix
    def set_stock(self,newStock):
        self.__stock=newStock
    @classmethod
    def valider_reference(self,ref):
        regex=r"^[a-zA-Z]{3}\d{3}$"
        if re.match(regex,ref):
            return True
        else:
            return False
    @abstractmethod
    def afficher(self):
        pass


class Alimentaire(Produit):
    def __init__(self,nom,prix,stock,reference,date_expiration):
        super().__init__(nom,prix,stock,reference)
        self.date_expiration=date_expiration
    def afficher(self):
        print(f"Produit Alimentaire: {self.nom}\n Prix: {self.get_prix()}DH\n Stock: {self.get_stock()}\nreference:{self.reference}\ndate d'expiration:{self.date_expiration}")


class Electronique(Produit):
    def __init__(self,nom,prix,stock,reference,garantie,marque):
        super().__init__(nom,prix,stock,reference)
        self.garantie=garantie
        self.marque=marque
    def afficher(self):
        print(f"Produit Electronique: {self.nom}\n Prix: {self.get_prix()}DH\n Stock: {self.get_stock()}\nreference:{self.reference}\ngarantie:{self.garantie}\nmarque:{self.marque}")


class Vêtement(Produit):
    def __init__(self,nom,prix,stock,reference,taille, couleur,matière):
        super().__init__(nom,prix,stock,reference)
        self.taille=taille
        self.couleur=couleur
        self.matière=matière


    def afficher(self):
        print(f"Produit Vêtement: {self.nom}\n Prix: {self.get_prix()}DH\n Stock: {self.get_stock()}\nreference:{self.reference}\ncouleur:{self.couleur}\nmatiére:{self.matière}")


#Créer des classes pour Client, Commande, Facture.
class Client:
    def __init__(self,id,nom, email):
        if Client.valider_codeClient(id):
            self.id = id
            self.nom = nom
            self.email = email
        else:
            raise ValueError("code client invalide!!")
    @classmethod
    def valider_codeClient(self,code):
        regex=r"^[a-zA-Z]{2,3}\d+$"
        if re.match(regex,code):
            return True
        else:
            return False
    def _str_(self):
        return f"{self.nom} ({self.email})"
class Commande:
    def __init__(self,produit,quantite):
        self.produit = produit
        self.quantite = quantite
class Facture:
    def __init__(self,client,list_command,date):
        self.client = client
        self.list_commands = list_command
        self.date = date
    def calcule_totale(self):
        totale=0
        for command in self.list_commands:
            totale+=command.produit.get_prix()*command.quantite
        return totale
    #Méthode pour afficher la facture
    def afficher_facture(self):
        print(f"Facture pour {self.client.nom} ({self.client.email})")
        print("Produits:")
        for command in self.list_commands:
            print(f"- {command.produit.nom} (Quantité: {command.quantite})")
        print(f"Total: {self.calcule_totale()} MAD")
        print(f"Date: {self.date}")
class Magasin:
    def __init__(self):
        self.produits = []
    
    def ajouter_produit(self,produit):
        self.produits.append(produit)
    
    def rechercher_produit(self,nom):
        for produit in self.produits:
            if produit.nom == nom:
                return produit
        return None
    
    def vente(self,client,commandes,date):
            commandes_valides=[]
            for command in commandes:
                try:
                    if command.produit in self.produits :
                        if  command.produit.get_stock() >=  command.quantite:
                            stock_actuel= command.produit.get_stock()
                            command.produit.set_stock(stock_actuel -  command.quantite)
                            commandes_valides.append(command)
                        else:
                          raise Exception("stock insuffisant")
                    else:
                       raise Exception("Produit non disponible ")
                except Exception as e:
                   print(f"Erreur : {e}")
            if commandes_valides:
                facture = Facture(client, commandes_valides, date)
                return facture
    def charger_donnee(self):
        for produit in self.produits:
            val=(produit.nom,produit.get_prix(),produit.get_stock(),produit.reference)
            col=("nom","prix","qt","ref")
            inserer("produits",col,val)



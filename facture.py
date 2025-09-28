import tkinter as tk
from pages_classes import *
from tkinter import ttk
from base_donner import *
from Rapport_statistique import *
f=tk.Tk()
f.title("Facture")
f.geometry("500x500+100+70")
txt1=tk.Label(f,text="nom de client:")
txt1.pack()
ent1=tk.Entry(f,width='50',justify="center")
ent1.pack()
txt2=tk.Label(f,text="Date")
txt2.pack()
ent2=tk.Entry(f,width='50',justify="center")
ent2.pack()
tk.Label(f, text="Nom du produit").pack()
ent3 = tk.Entry(f,width='50',justify="center")
ent3.pack()

tk.Label(f, text="Quantité").pack()
ent4= tk.Entry(f,width='50',justify="center")
ent4.pack()
def generer_commande():
    global list_commande
    list_commande=[]
    produits =get_produit(ent3.get())
    if produits:
        for produit in produits:
           p1=Alimentaire(produit[1],produit[2],produit[3],produit[4],"00/00/0000")
           quantite = int(ent4.get())
           com1=Commande(p1, quantite)
           list_commande.append(com1)
        return list_commande
    else:
        exit("Ce produit n'est plus disponible ou accessible actuellement")

def afficher_facture():
    list_facture=[]
    global tree
    tree = ttk.Treeview(f, columns=("client","Email de client" ,"produits", "quantite","date", "totale"), show='headings')
    tree.heading("client",text="client")
    tree.heading("Email de client",text="Email de client")
    tree.heading("produits", text="produits")
    tree.heading("quantite", text="quantite")
    tree.heading("date", text="date")
    tree.heading("totale", text="totale")
    tree.pack()
    client=ent1.get()
    date=ent2.get()
    commands=generer_commande()
    facture=Facture(client,commands,date)
    list_facture.append(facture)
    exporter_rapport_ventes(list_facture)
    totale=facture.calcule_totale()
    list_client=get_client(ent1.get())
    if list_client:
        for cli in list_client:
           c1=Client(cli[0],cli[1],cli[2])
           email=c1.email
    else:
        exit("Ce client n'a passé aucune commande")
    tree.insert('', 'end', values=(facture.client,email, commands[0].produit.nom, commands[0].quantite, facture.date, totale))

btn=tk.Button(f,text="Afficher la facture",fg="white",bg="black",command=afficher_facture)
btn.pack()
f.mainloop()
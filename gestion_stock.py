import tkinter as tk
from tkinter import ttk
from pages_classes import *
from base_donner import *
from sevgarder_donnee import *
fen=tk.Tk()
fen.title("gestion de stock")
fen.geometry("500x500+600+70")
text0=tk.Label(fen,text="ID")
text0.place(x=20,y=0)
entry0=tk.Entry(fen,width="50",justify="center")
entry0.place(x=160,y=0)
text1=tk.Label(fen,text="Nom produit:")
text1.place(x=20,y=30)
entry1=tk.Entry(fen,width="50",justify="center")
entry1.place(x=160,y=30)

text2=tk.Label(fen,text="Prix:")
text2.place(x=20,y=60)
entry2=tk.Entry(fen,width="50",justify="center")
entry2.place(x=160,y=60)

text3=tk.Label(fen,text="Stock:")
text3.place(x=20,y=90)
entry3=tk.Entry(fen,width="50",justify="center")
entry3.place(x=160,y=90)

text4=tk.Label(fen,text="Référence (Exemple:'VET263'):")
text4.place(x=0,y=120)
entry4=tk.Entry(fen,width="50",justify="center")
entry4.place(x=160,y=120)

text5=tk.Label(fen,text="Type de produit:")
text5.place(x=10,y=150)
choix = tk.StringVar()
choix.set("Choisir une option")
options = ["Alimentaire", "Electronique", "Vêtement"]
entry5=tk.OptionMenu(fen,choix,*options)
entry5.place(x=160,y=150)
def reset_treeview(tab):
        for item in tab.get_children():
           tab.delete(item)
        list = afficher("produits")
        for ligne in list:
           tab.insert('', "end", values=ligne)
def Ajouter():
    nom=entry1.get()
    prix=entry2.get()
    stock=entry3.get()
    Reference=entry4.get()
    type=choix.get()
    if type=="Alimentaire":
        date=ent1.get()
        produit=Alimentaire(nom,prix,stock,Reference,date)
    elif type=="Electronique":
        garantie=ent1.get()
        marque=ent2.get()
        produit=Electronique(nom,prix,stock,Reference,garantie,marque)
    else:
        Taille=ent1.get()
        Couleur=ent2.get()
        Matiére=ent3.get()
        produit=Vêtement(nom,prix,stock,Reference,Taille,Couleur,Matiére)
    stock=Magasin()
    stock.ajouter_produit(produit)
    stock.charger_donnee()
    reset_treeview(tree)
    sauvegarder_donnees(afficher("produits"))
    fen_type.destroy()
def valider_type():
    global ent1,ent2,ent3,fen_type
    type=choix.get()
    fen_type=tk.Tk()
    fen_type.geometry("500x500+10+70")
    if type=="Alimentaire":
        txt_date=tk.Label(fen_type,text="date d'expiration:")
        txt_date.pack()
        ent1=tk.Entry(fen_type,width="50",justify="center")
        ent1.pack()
    elif type=="Electronique":
        txt1=tk.Label(fen_type,text="garantie:")
        txt1.pack()
        ent1=tk.Entry(fen_type,width="50",justify="center")
        ent1.pack()
        txt2=tk.Label(fen_type,text="marque:")
        txt2.pack()
        ent2=tk.Entry(fen_type,width="50",justify="center")
        ent2.pack()
    else:
        txt1=tk.Label(fen_type,text="Taille:")
        txt1.pack()
        ent1=tk.Entry(fen_type,width="50",justify="center")
        ent1.pack()
        txt2=tk.Label(fen_type,text="Couleur:")
        txt2.pack()
        ent2=tk.Entry(fen_type,width="50",justify="center")
        ent2.pack()
        txt3=tk.Label(fen_type,text="Matiére:")
        txt3.pack()
        ent3=tk.Entry(fen_type,width="50",justify="center")
        ent3.pack()
    btn=tk.Button(fen_type,text="Ajouter",fg="white",bg="blue",command=Ajouter)
    btn.pack()
def update():
    id=entry0.get()
    nom=entry1.get()
    prix=entry2.get()
    qut=entry3.get()
    ref=entry4.get()
    valure=(nom,prix,qut,ref)
    id=entry0.get()
    colonne=('id','nom','prix','qt','ref')
    modifier("produits",colonne,valure,id)
    reset_treeview(tree)
Bup=tk.Button(fen,text='Update',fg="white",bg="green",command=update)
Bup.place(x=130,y=190)
def on_click(event):
    s=tree.focus()
    v=tree.item(s)['values']
    entry0.delete(0,tk.END)
    entry1.delete(0,tk.END)
    entry2.delete(0,tk.END)
    entry3.delete(0,tk.END)
    entry4.delete(0,tk.END)
    if v:
        entry0.insert(0,v[0])
        entry1.insert(0,v[1])
        entry2.insert(0,v[2])
        entry3.insert(0,v[3])
        entry4.insert(0,v[4])

global tree
tree = ttk.Treeview(fen, columns=("ID","Nom", "Prix", "Stock", "Référence"), show='headings')
tree.heading("ID",text="ID")
tree.heading("Nom", text="Nom")
tree.heading("Prix", text="Prix")
tree.heading("Stock", text="Stock")
tree.heading("Référence", text="Référence")
tree.place(x=0,y=300)
reset_treeview(tree)

def delete():
    id=entry0.get()
    supprimer("produits","id",id)
    reset_treeview(tree)
Bsup=tk.Button(text='delete',fg="white",bg="red",command=delete)
Bsup.place(x=200,y=190)
   
btn_valider=tk.Button(fen,text="Enregister",fg="white",bg="blue",command=valider_type)
btn_valider.place(x=50,y=190)
tree.bind("<ButtonRelease-1>",on_click)
fen.mainloop()
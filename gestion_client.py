from base_donner import*
from pages_classes import *
import tkinter as tk
from tkinter import ttk
def reset_treeview(tab):
        for item in tab.get_children():
           tab.delete(item)
        list = afficher("client")
        for ligne in list:
           tab.insert('', "end", values=ligne)
f=tk.Tk()
f.title("l'interface de client")
f.geometry("500x500+100+70")
tk.Label(f,text="Code (exemple:'CLT001'):").pack()
code_entry=tk.Entry(f,width="50",justify="center")
code_entry.pack()
tk.Label(f,text="Nom:").pack()
nom_entry=tk.Entry(f,width="50",justify="center")
nom_entry.pack()
tk.Label(f,text="Email:").pack()
email_entry=tk.Entry(f,width="50",justify="center")
email_entry.pack()
def ajouter_():
    code=code_entry.get()
    nom=nom_entry.get()
    email=email_entry.get()
    col=("codec","nomc","emailc")
    val=(code,nom,email)
    inserer("client",col,val)
    reset_treeview(tree)


tk.Button(f,text="Enregister",fg="white",bg="blue",width="20",command=ajouter_).pack()
global tree
tree = ttk.Treeview(f, columns=("Code","Nom", "Email"), show='headings')
tree.heading("Code",text="Code")
tree.heading("Nom", text="Nom")
tree.heading("Email", text="Email")
tree.pack()
reset_treeview(tree)
f.mainloop()
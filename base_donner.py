import sqlite3
requeteProduits="""
    CREATE TABLE IF NOT EXISTS produits (
        id INTeger Primary Key AutoIncrement,
        nom VARCHAR(50),
        prix REAL,
        qt INT,
        ref VARCHAR(50)
    )
"""
requeteClient="""
    CREATE TABLE IF NOT EXISTS client (
        codec VARCHAR(50) Primary key,
        nomc VARCHAR(50),
        emailc  VARCHAR(255)
    )
"""
fdb="stock_101.db"
def create_table(REQ):
    connexion=sqlite3.connect(fdb)
    curseur=connexion.cursor()
    curseur.execute(REQ)
    connexion.commit()
    connexion.close()

create_table(requeteClient)

def inserer(nomTable,colonne,valeurs):
    connexion=sqlite3.connect(fdb)
    curseur=connexion.cursor()
    curseur.execute(f"INSERT INTO {nomTable} {colonne} VALUES {valeurs}")
    connexion.commit()
    connexion.close()

def afficher(nomTable):
    connexion=sqlite3.connect(fdb)
    info=[]
    curseur=connexion.cursor()
    curseur.execute(f"SELECT *  FROM {nomTable}")
    for l in curseur:
        info.append(l)
    connexion.close()
    return info
def modifier(nomTable,col,vm,i):
    connexion=sqlite3.connect(fdb)
    curseur=connexion.cursor()
    req=f"UPDATE {nomTable} SET {col[1]}=? , {col[2]}=?  , {col[3]}=?,{col[4]}=? WHERE {col[0]}=?"
    curseur.execute(req,(*vm,i))
    connexion.commit()
    connexion.close() 

def modifierClient(nomTable,col,vm,i):
    connexion=sqlite3.connect(fdb)
    curseur=connexion.cursor()
    req=f"UPDATE {nomTable} SET {col[1]}=? , {col[2]}=?   WHERE {col[0]}={i}"
    curseur.execute(req,vm)
    connexion.commit()
    connexion.close() 

def supprimer(nomTable,nomId,i):
    connexion=sqlite3.connect(fdb)
    curseur=connexion.cursor()
    req=f"DELETE FROM {nomTable} WHERE {nomId}={i}"
    curseur.execute(req)
    connexion.commit()
    connexion.close() 
def get_produit(nom):
    connexion = sqlite3.connect(fdb)
    curseur = connexion.cursor()
    curseur.execute(f"SELECT * FROM produits WHERE nom = ?", (nom,))
    resultat = curseur.fetchall()
    connexion.close()
    return resultat

def get_client(nom):
    connexion = sqlite3.connect(fdb)
    curseur = connexion.cursor()
    curseur.execute(f"SELECT * FROM client WHERE nomc = ?", (nom,))
    resultat = curseur.fetchall()
    connexion.close()
    return resultat

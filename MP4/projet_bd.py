import sqlite3


conn = sqlite3.connect("annuaire.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS ANNUAIRE(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT,
        prenom TEXT,
        telephone TEXT,
        email TEXT,
        qualite TEXT
    )""")
conn.commit()


def ajouter(data):
    cur.execute(
        "INSERT INTO ANNUAIRE(nom, prenom, telephone, email, qualite) "
        "VALUES(?,?,?,?,?)",
        data
    )
    conn.commit()


def remove_tel(data):
    cur.execute("DELETE FROM ANNUAIRE WHERE telephone = ?", data)
    conn.commit()


def remove_email(data):
    cur.execute("DELETE FROM ANNUAIRE WHERE email = ?", data)
    conn.commit()


def remove_nomprenom(data):
    cur.execute("DELETE FROM ANNUAIRE WHERE nom = ? AND prenom = ?", data)
    conn.commit()


def search_prenom(data):
    cur.execute("SELECT * FROM ANNUAIRE WHERE prenom = ?", data)
    return cur.fetchall()


def search_nom(data):
    cur.execute("SELECT * FROM ANNUAIRE WHERE nom = ?", data)
    return cur.fetchall()


def search_tel(data):
    cur.execute("SELECT * FROM ANNUAIRE WHERE telephone = ?", data)
    return cur.fetchall()


def search_email(data):
    cur.execute("SELECT * FROM ANNUAIRE WHERE email = ?", data)
    return cur.fetchall()


def rechercher(attribut, valeur):
    attributs = ["nom", "prenom", "telephone", "email", "qualite"]
    if attribut not in attributs:
        return []

    requete = "SELECT * FROM ANNUAIRE WHERE " + attribut + " = ?"
    cur.execute(requete, [valeur])
    return cur.fetchall()


def afficher_resultats(resultats):
    if len(resultats) == 0:
        print("enregistrement inconnu")
    else:
        for resultat in resultats:
            print("id :", resultat[0])
            print("nom :", resultat[1])
            print("prenom :", resultat[2])
            print("telephone :", resultat[3])
            print("email :", resultat[4])
            print("qualite :", resultat[5])
            print()


def demander_attribut():
    print("Attribut : nom, prenom, telephone, email, qualite")
    attribut = input("Quel attribut ? ").strip().lower()

    while attribut not in ["nom", "prenom", "telephone", "email", "qualite"]:
        print("Attribut inconnu.")
        attribut = input("Quel attribut ? ").strip().lower()

    return attribut



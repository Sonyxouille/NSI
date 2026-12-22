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


def rechercher_plusieurs_attributs():
    nombre = input("Combien d'attributs utiliser (2 à 5) ? ").strip()

    while not nombre.isdigit() or int(nombre) < 2 or int(nombre) > 5:
        print("Saisissez un nombre entre 2 et 5.")
        nombre = input("Combien d'attributs utiliser (2 à 5) ? ").strip()

    attributs = []
    valeurs = []

    for i in range(int(nombre)):
        attribut = demander_attribut()

        while attribut in attributs:
            print("Cet attribut a déjà été choisi.")
            attribut = demander_attribut()

        attributs.append(attribut)
        valeur = input("Valeur pour " + attribut + " : ").strip()
        valeurs.append(valeur)

    conditions = []
    for attribut in attributs:
        conditions.append(attribut + " = ?")

    requete = "SELECT * FROM ANNUAIRE WHERE " + " AND ".join(conditions)
    cur.execute(requete, valeurs)
    afficher_resultats(cur.fetchall())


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


def ajouter_enregistrements():
    nombre = input("Combien d'enregistrements voulez-vous ajouter ? ")

    while not nombre.isdigit() or int(nombre) <= 0:
        print("Veuillez saisir un nombre entier positif.")
        nombre = input("Combien d'enregistrements voulez-vous ajouter ? ")

    for i in range(1, int(nombre) + 1):
        print("ajout n°", i)
        saisie = input(
            "nom, prenom, numéro de téléphone (commence par 0), email, qualité\n"
            "(peut être vide mettre 1 espace après la virgule): "
        )

        valeurs = saisie.split(",")

        while len(valeurs) != 5:
            print("Veuillez saisir les 5 informations séparées par des virgules.")
            saisie = input(
                "nom, prenom, numéro de téléphone (commence par 0), email, qualité\n"
                "(peut être vide mettre 1 espace après la virgule): "
            )
            valeurs = saisie.split(",")

        nom = valeurs[0].strip()
        prenom = valeurs[1].strip()
        telephone = valeurs[2].strip()
        email = valeurs[3].strip()
        qualite = valeurs[4].strip()

        while not telephone.startswith("0") or len(telephone) != 10 or not telephone.isdigit():
            print("Le numéro de téléphone doit commencer par 0 et contenir 10 chiffres.")
            telephone = input("numéro de téléphone : ").strip()

        ajouter((nom, prenom, telephone, email, qualite))
        print("Enregistrement ajouté.")


def rechercher_enregistrement():
    attribut = demander_attribut()
    valeur = input("Valeur à rechercher : ").strip()
    afficher_resultats(rechercher(attribut, valeur))


def afficher_repertoire():
    cur.execute("SELECT * FROM ANNUAIRE")
    resultats = cur.fetchall()

    if len(resultats) == 0:
        print("Le répertoire est vide.")
    else:
        afficher_resultats(resultats)


def menu_recherche():
    print("1- Voir tout le répertoire")
    print("2- Rechercher par un attribut")
    print("3- Rechercher par plusieurs attributs")
    choix = input("Quel est votre choix ? ").strip()

    while choix not in ["1", "2", "3"]:
        choix = input("Quel est votre choix ? ").strip()

    if choix == "1":
        afficher_repertoire()
    elif choix == "2":
        rechercher_enregistrement()
    else:
        rechercher_plusieurs_attributs()


def modifier_enregistrement():
    attribut = demander_attribut()
    valeur = input("Valeur à rechercher : ").strip()
    resultats = rechercher(attribut, valeur)

    if len(resultats) == 0:
        print("enregistrement inconnu")
        return

    afficher_resultats(resultats)
    id_enregistrement = input("Saisissez l'id de l'enregistrement à modifier : ").strip()

    cur.execute("SELECT * FROM ANNUAIRE WHERE id = ?", [id_enregistrement])
    enregistrement = cur.fetchone()

    if enregistrement is None:
        print("enregistrement inconnu")
        return

    nouvel_attribut = demander_attribut()
    nouvelle_valeur = input("Nouvelle valeur : ").strip()

    if nouvel_attribut == "telephone":
        while not nouvelle_valeur.startswith("0") or len(nouvelle_valeur) != 10 or not nouvelle_valeur.isdigit():
            print("Le numéro de téléphone doit commencer par 0 et contenir 10 chiffres.")
            nouvelle_valeur = input("Nouvelle valeur : ").strip()

    requete = "UPDATE ANNUAIRE SET " + nouvel_attribut + " = ? WHERE id = ?"
    cur.execute(requete, (nouvelle_valeur, id_enregistrement))
    conn.commit()
    print("Enregistrement modifié.")


def supprimer_enregistrement():
    attribut = demander_attribut()
    valeur = input("Valeur de l'enregistrement à supprimer : ").strip()
    resultats = rechercher(attribut, valeur)

    if len(resultats) == 0:
        print("enregistrement inconnu")
        return

    afficher_resultats(resultats)
    id_enregistrement = input("Saisissez l'id de l'enregistrement à supprimer : ").strip()

    cur.execute("SELECT * FROM ANNUAIRE WHERE id = ?", [id_enregistrement])
    if cur.fetchone() is None:
        print("enregistrement inconnu")
        return

    cur.execute("DELETE FROM ANNUAIRE WHERE id = ?", [id_enregistrement])
    conn.commit()
    print("Enregistrement supprimé.")


def menu():
    choix = ""

    while choix != "5":
        print()
        print("1- Ajouter un ou plusieurs enregistrements")
        print("2- Rechercher dans le répertoire")
        print("3- Modification d'un enregistrement")
        print("4- Suppression d'un enregistrement")
        print("5- Quitter")
        print()

        choix = input("Quel est votre choix ? ").strip()

        while choix not in ["1", "2", "3", "4", "5"]:
            choix = input("Quel est votre choix ? ").strip()

        if choix == "1":
            ajouter_enregistrements()
        elif choix == "2":
            menu_recherche()
        elif choix == "3":
            modifier_enregistrement()
        elif choix == "4":
            supprimer_enregistrement()

    cur.close()
    conn.close()

menu()
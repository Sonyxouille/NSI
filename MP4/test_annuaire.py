import sqlite3
import random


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

noms = [
    "Martin", "Bernard", "Thomas", "Petit", "Robert", "Richard", "Durand", "Dubois", "Moreau", "Laurent",
    "Simon", "Michel", "Lefebvre", "Leroy", "Roux", "David", "Bertrand", "Morel", "Fournier", "Girard",
    "Bonnet", "Dupont", "Lambert", "Fontaine", "Rousseau", "Vincent", "Muller", "Lefèvre", "Faure", "André",
    "Mercier", "Blanc", "Guérin", "Boyer", "Garnier", "Chevalier", "François", "Legrand", "Gauthier", "Garcia",
    "Perrin", "Robin", "Clément", "Morin", "Nicolas", "Henry", "Roussel", "Mathieu", "Gautier", "Masson",
    "Marchand", "Duval", "Denis", "Dumont", "Marie", "Lemaire", "Noël", "Meyer", "Dufour", "Meunier",
    "Brun", "Blanchard", "Giraud", "Joly", "Rivière", "Lucas", "Brunet", "Gaillard", "Barbier", "Arnaud",
    "Martinez", "Gérard", "Roche", "Renard", "Schmitt", "Roy", "Leroux", "Colin", "Vidal", "Caron",
    "Picard", "Roger", "Fabre", "Aubert", "Lemoine", "Renaud", "Dumas", "Lacroix", "Olivier", "Philippe",
    "Bourgeois", "Pierre", "Benoît", "Rey", "Leclerc", "Payet", "Rolland", "Leclercq", "Guillaume", "Lecomte",
]
prenoms = [
    "Adam", "Alice", "Alexandre", "Amandine", "Amine", "Anaïs", "Antoine", "Aurélie", "Arthur", "Ambre",
    "Baptiste", "Bastien", "Benjamin", "Camille", "Capucine", "Célia", "Charlotte", "Chloé", "Clara", "Clément",
    "Damien", "David", "Diane", "Dylan", "Elena", "Élise", "Éloïse", "Emma", "Enzo", "Éthan",
    "Eva", "Fabien", "Fanny", "Fatima", "Florian", "Gabriel", "Gaspard", "Guillaume", "Hugo", "Inès",
    "Isaac", "Jade", "Jules", "Julia", "Julien", "Juliette", "Kévin", "Karim", "Laura", "Léa",
    "Léo", "Léna", "Liam", "Lilou", "Lina", "Lisa", "Louis", "Louise", "Lucas", "Lucie",
    "Maël", "Manon", "Marie", "Margaux", "Mathéo", "Mathilde", "Maxime", "Mehdi", "Mila", "Nathan",
    "Nina", "Noah", "Noémie", "Nolan", "Océane", "Olivia", "Oscar", "Paul", "Pauline", "Pierre",
    "Quentin", "Raphaël", "Rayan", "Romain", "Romane", "Rose", "Sacha", "Samuel", "Sarah", "Simon",
    "Sofia", "Théo", "Thomas", "Timéo", "Tom", "Valentin", "Victor", "Yanis", "Yasmine", "Zoé",
]
qualites = ["famille", "ami", "collegue", "medecin", "autre"]

nombre = input("Combien d'enregistrements ajouter ? (100 par défaut) : ").strip()
if nombre == "":
    nombre = 100
else:
    while not nombre.isdigit() or int(nombre) <= 0:
        print("Veuillez saisir un nombre entier positif.")
        nombre = input("Combien d'enregistrements ajouter ? ").strip()
    nombre = int(nombre)

for i in range(nombre):
    nom = random.choice(noms)
    prenom = random.choice(prenoms)
    telephone = random.choice(["06", "07"]) + str(random.randint(0, 99999999)).zfill(8)
    email = prenom.lower() + "." + nom.lower() + str(random.randint(1, 9999)) + "@test.fr"
    qualite = random.choice(qualites)

    cur.execute(
        "INSERT INTO ANNUAIRE(nom, prenom, telephone, email, qualite) "
        "VALUES(?,?,?,?,?)",
        (nom, prenom, telephone, email, qualite)
    )

conn.commit()
cur.close()
conn.close()

print(nombre, "enregistrements ajoutés.")

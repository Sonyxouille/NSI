import random

voitures = []

class Voiture:
    def __init__(self, immatriculation, marque, nom_proprio, abonnement, place):
        self.immatriculation = immatriculation
        self.marque = marque
        self.nom_proprio = nom_proprio
        self.abonnement = abonnement
        self.place = place
        voitures.append(self)

    def get_immatriculation(self):
        return self.immatriculation

    def get_marque(self):
        return self.marque

    def get_proprio(self):
        return self.nom_proprio

    def get_abonnement(self):
        return self.abonnement

    def get_place(self):
        return self.place

class Parking:
    def __init__(self) -> None:
        self.places = {}
        for etage in range(5):
             for place in range(1, 81):
                  self.places[etage * 100 + place] = None
        self.abonne = []
        for v in voitures:
            if v.get_abonnement():
                self.abonner(v)

    def recup_donnees_voiture(self, v):
            return (v.get_immatriculation(), v.get_marque(), v.get_proprio(),
                    v.get_abonnement(), v.get_place())

    def place_non_reserve(self):
        reservees = []
        dispo = []
        for a in self.abonne:
            reservees.append(a.get_place())
        for place in self.places:
            if place not in reservees:
                dispo.append(place)
        return random.choice(dispo)

    def abonner(self, v):
        if v in self.abonne:
            return "Vous êtes déja abonné"

        if len(self.abonne) >= 400:
            v.abonnement = False
            return f"{v.get_immatriculation()} ne peut pas s'abonné : parking plein"

        if v.get_place() is None:
            v.place = self.place_non_reserve()
        v.abonnement = True
        self.abonne.append(v)
        return f"Vous êtes abonné et avez la place {v.get_place()}"

    def desabonner(self, v):
        if v not in self.abonne:
            return "Vous n'êtes pas abonné"
        self.abonne.remove(v)
        v.abonnement = False
        v.place = None
        return "Vous n'êtes plus abonné"

    def affecter(self, v, place):
        if place not in self.places:
            return "Cette place n'existe pas"
        if self.places[place] is not None:
            return "Place déjà occupée"
        self.places[place] = v
        return f"La voiture immatriculée {v.get_immatriculation()} est garée à la place {place}"

    def liberer(self, place):
        if place in self.places:
            self.places[place] = None

    def est_libre(self, place):
        if self.places[place] == None:
            return True
        else:
            return False

    def quelle_voiture(self, place):
        return self.places[place]

    def places_abonnes_occupees(self):
        resultat = []
        for a in self.abonne:
            if self.places[a.get_place()] != None and self.places[a.get_place()] != a:
                resultat.append(a.get_place())
        return resultat

    def nb_places_libres(self):
            reservees = []
            compteur = 0
            for a in self.abonne:
                reservees.append(a.get_place())
            print(self.places.items())
            for n,v in self.places.items():
                if v == None and n not in reservees:
                    compteur += 1
            return compteur

    def afficher_niveau(self, niveau):
        reservees = []
        for a in self.abonne:
            reservees.append(a.get_place())
        for i in range(1, 81, 20):
            ligne = ""
            for p in range(i, i + 20):
                n = niveau * 100 + p
                if self.places[n] is not None:
                    ligne += "X "
                elif n in reservees:
                    ligne += "R "
                else:
                    ligne += ". "
            print(ligne)

paul = Voiture("AEK","AUDI","PAUL",False,None)
parking = Parking()
print(parking.recup_donnees_voiture(paul))
print(parking.abonner(paul))
print(parking.affecter(paul, paul.get_place()))
print(parking.est_libre(paul.get_place()))
print(parking.nb_places_libres())
print(parking.places_abonnes_occupees())
parking.afficher_niveau(paul.get_place() // 100) # Je divise par 100 pour afficher le niveau
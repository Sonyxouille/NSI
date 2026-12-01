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
    MAX_ABONNES = 400  # ta limite de départ

    def __init__(self) -> None:
        # numéro de place -> voiture garée (None si libre)
        self.places = {n * 100 + p: None for n in range(5) for p in range(1, 81)}
        self.abonne = []
        for v in voitures:
            if v.get_abonnement():
                self.abonner(v)

    def recup_donnees_voiture(self, v):
        return (v.get_immatriculation(), v.get_marque(), v.get_proprio(),
                v.get_abonnement(), v.get_place())

    # ---------- abonnements ----------
    def _place_non_reservee(self):
        reservees = {a.get_place() for a in self.abonne}
        print(reservees,"ea")
        dispo = [n for n in self.places if n not in reservees]
        return random.choice(dispo)

    def abonner(self, v):
        if v in self.abonne:
            return "Vous êtes déjà abonné"
        if len(self.abonne) >= self.MAX_ABONNES:
            v.abonnement = False
            print(f"{v.get_immatriculation()} n'a pas pu être abonné : plus de place")
            return "Vous ne pouvez pas vous abonner, parking plein"
        if v.get_place() is None:
            v.place = self._place_non_reservee()
        v.abonnement = True
        self.abonne.append(v)
        return f"Vous êtes maintenant abonné et vous avez la place {v.get_place()}"

    def desabonner(self, v):
        if v not in self.abonne:
            return "Vous n'êtes pas abonné"
        self.abonne.remove(v)
        v.abonnement = False
        v.place = None
        return "Abonnement annulé"

    # ---------- places ----------
    def affecter(self, v, place):
        if place not in self.places:
            return "Cette place n'existe pas"
        if self.places[place] is not None:
            return "Place déjà occupée"
        self.places[place] = v
        return f"{v.get_immatriculation()} est garée à la place {place}"

    def liberer(self, place):
        if place in self.places:
            self.places[place] = None

    def est_libre(self, place):
        return self.places[place] is None

    def quelle_voiture(self, place):
        return self.places[place]

    def places_abonnes_occupees_par_autres(self):
        return [a.get_place() for a in self.abonne
                if self.places[a.get_place()] not in (None, a)]

    def nb_places_libres(self):
        reservees = {a.get_place() for a in self.abonne}
        return sum(1 for n, v in self.places.items()
                   if v is None and n not in reservees)

    # ---------- affichage ----------
    def afficher_niveau(self, niveau):
        reservees = {a.get_place() for a in self.abonne}
        for debut in range(1, 81, 20):  # 4 lignes de 20 places
            ligne = ""
            for p in range(debut, debut + 20):
                n = niveau * 100 + p
                if self.places[n] is not None:
                    ligne += "X "      # occupée
                elif n in reservees:
                    ligne += "R "      # réservée libre
                else:
                    ligne += ". "      # libre
            print(ligne)


# ---------- tests ----------
paul = Voiture("AEK", "AUDI", "PAUL", False, None)
parking = Parking()
print(parking.recup_donnees_voiture(paul))
print(parking.abonner(paul))
print(parking.affecter(paul, paul.get_place()))
print(parking.est_libre(paul.get_place()))
print(parking.nb_places_libres())
print(parking.places_abonnes_occupees_par_autres())
parking.afficher_niveau(paul.get_place() // 100)
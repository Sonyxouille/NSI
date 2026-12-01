import random
voiture = []

class Voiture:
    def __init__(self,immatriculation,marque,nom_proprio,abonnement,place):
        self.immatriculation = immatriculation
        self.marque = marque
        self.nom_proprio = nom_proprio
        self.abonnement = abonnement
        self.place = place
        voiture.append(self)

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
        self.parking = [False] * 480
        self.abonne = []
        for i in voiture:
            if i.get_abonnement() == True:
                self.abonne.append(i)
                if i.get_place() == None:
                    etage = random.randint(0,4) * 100
                    place = random.randint(0,79)
                    n = 0
                    for j in self.parking:
                        if j != False:
                            n+=1
                    if n < 400:
                        while self.parking[(etage + place)] != False:
                            etage = random.randint(0,4) * 100
                            place = random.randint(0,79)
                        i.place = etage + place
                        self.parking[i.place] = True
                    else:
                        i.abonnement = False
                        print(f"i a était désabonné pour manque de place dans le parking")
                self.parking[i.get_place()] = True

    def recup_donnees_voiture(self,voiture):
        immatriculation = voiture.get_immatriculation()
        marque = voiture.get_marque()
        nom_proprio = voiture.get_proprio()
        abonnement = voiture.get_abonnement()
        place = voiture.get_place()
        return immatriculation,marque,nom_proprio,abonnement,place

    def inscription(self,voiture):
        if voiture.abonnement == True:
            return
        etage = random.randint(0,4) * 100
        place = random.randint(0,79)
        n = 0
        for i in self.parking:
            if i != False:
                n+=1
        if n < 400:
            while self.parking[(etage + place)] != False:
                etage = random.randint(0,4) * 100
                place = random.randint(0,79)
            voiture.place = etage + place
            self.parking[voiture.place] = True
            voiture.abonnement = True
            self.abonne.append(voiture)
            return f"Vous êtes maintenant abonné et vous avez la place {voiture.place}"
        return f"Vous ne pouvez pas vous abonné, parking plein"

tuture = Voiture("AEK","AUDI","PAUL",False,None)
parking = Parking()
print(parking.recup_donnees_voiture(tuture))
print(parking.inscription(tuture))
print(parking.recup_donnees_voiture(tuture))
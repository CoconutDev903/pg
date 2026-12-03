class Auto:
    def __init__(self, spz, znacka, spotreba, kapacita):
        self.spz = spz
        self.znacka = znacka
        self.spotreba = spotreba
        self.kapacita = kapacita
        self.palivo = 0
        self.najeto = 0

    def natankuj(self, litry):
        if litry > self.kapacita - self.palivo:
            raise ValueError("Nelze natankovat vic, nez je v nadrzi mista")
        self.palivo += litry

    def dojezd(self):
        return 100 * self.palivo / self.spotreba

    def jed(self, km):
        if km > self.dojezd():
            raise ValueError("Nelze ujet na zbyvajici palivo v nadrzi")
        self.najeto += km
        self.palivo -= km * self.spotreba / 100       
    
    def __str__(self):
        return f"{self.znacka} {self.spz}: {self.spotreba} km/100, {self.palivo}/{self.kapacita} l, {self.najeto} km"

class Garaz:
    def __init__(self, nazev):
        self.nazev = nazev
        self.auta = []
        
    def pridej(self, auto):
        self.auta.append(auto)

    def najdi(self, spz):
        for auto in self.auta:
            if auto.spz == spz:
                return auto
        return None

    def celekm_najeto(self):
        najezd = 0
        for auto in self.auta:
            najezd += auto.najeto
        return najezd

    def potrebuje_natankovat(self):
        seznam = []
        for auto in self.auta:
            if auto.palivo == 0:
                seznam.append(auto)
        return seznam

    
if __name__ == "__main__":
    a = Auto("Ice1234", "Ford Transit", 8.5, 90)
    print(a)
    a.natankuj(90)
    print(a)
    print(a.dojezd())
    a.jed(1000)
    print(a)
    g = Garaz("Jedna")
    print(g)
    g.pridej(a)
    print(g)
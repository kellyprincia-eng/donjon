class PNJ:
    def __init__(self, nom):
        self.nom = nom

    def parler(self):
        return f"Bonjour, je suis {self.nom}."


class Marchand(PNJ):
    def __init__(self, nom, articles):
        super().__init__(nom)
        self.articles = articles

    def parler(self):
        return f"{super().parler()} J'ai {len(self.articles)} articles à vendre."


class Garde(PNJ):

    def parler(self):
        return "Halte ! On ne passe pas."


class Aubergiste(Marchand):
    def __init__(self, nom, prix_chambre):
        super().__init__(nom, ["chambre"])
        self.prix_chambre = prix_chambre

    def parler(self):
        return f"{super().parler()} Une chambre coûte {self.prix_chambre} pièces."


# TODO : Marchand, Garde, Aubergiste

def visiter(pnjs):
    return [pnj.parler() for pnj in pnjs]


if __name__ == "__main__":
    village = [PNJ("Tom"), Marchand("Gilda", ["épée", "bouclier"]), Garde("Bors"), Aubergiste("Mia", 5)]
    assert visiter(village) == [
        "Bonjour, je suis Tom.",
        "Bonjour, je suis Gilda. J'ai 2 articles à vendre.",
        "Halte ! On ne passe pas.",
        "Bonjour, je suis Mia. J'ai 1 articles à vendre. Une chambre coûte 5 pièces.",
    ]
    assert isinstance(village[3], Marchand) and isinstance(village[3], PNJ)
    assert Aubergiste.__mro__ == (Aubergiste, Marchand, PNJ, object)
    print("Tous les tests passent !")

from abc import ABC, abstractmethod
from strategies import StrategieAleatoire, StrategieMaline

_TYPES_JOUEURS = {}


def enregistrer(type_joueur):
    """Décorateur qui associe un nom de joueur à sa fonction de création."""
    def decorer(fonction):
        _TYPES_JOUEURS[type_joueur] = fonction
        return fonction
    return decorer


class Joueur(ABC):
    """Classe abstraite représentant un participant à la partie."""

    def __init__(self, nom, symbole):
        self.nom = nom
        self.symbole = symbole

    @abstractmethod
    def choisir_colonne(self, plateau):
        ...


class JoueurHumain(Joueur):
    """Joueur contrôlé au clavier dans le terminal."""

    def choisir_colonne(self, plateau):
        saisie = input(f"{self.nom} ({self.symbole}), colonne (0-6) ou 'u' pour annuler : ")
        if saisie.strip().lower() == "u":
            return "undo"
        return int(saisie)


class JoueurBot(Joueur):
    """Joueur automatisé qui délègue son choix à une stratégie d'IA."""

    def __init__(self, nom, symbole, strategie):
        super().__init__(nom, symbole)
        self.strategie = strategie

    def choisir_colonne(self, plateau):
        return self.strategie.calculer_colonne(plateau, self.symbole)


@enregistrer("humain")
def _creer_humain(nom, symbole):
    return JoueurHumain(nom, symbole)


@enregistrer("ia_aleatoire")
def _creer_ia_aleatoire(nom, symbole):
    return JoueurBot(nom, symbole, StrategieAleatoire())


@enregistrer("ia_malin")
def _creer_ia_malin(nom, symbole):
    return JoueurBot(nom, symbole, StrategieMaline())


def creer_joueur(type_joueur, nom, symbole):
    """Point d'entrée unique pour créer n'importe quel type de joueur."""
    if type_joueur not in _TYPES_JOUEURS:
        raise ValueError(f"Type de joueur inconnu : {type_joueur}")
    return _TYPES_JOUEURS[type_joueur](nom, symbole)
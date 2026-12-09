from fabriques import creer_joueur, JoueurBot, JoueurHumain
from plateau import Plateau
from strategies import StrategieAleatoire, StrategieIA, StrategieMaline


class FausseStrategie(StrategieIA):
    """Stratégie de test : renvoie toujours la colonne 4 et note ses appels."""

    def __init__(self):
        self.appels = []

    def calculer_colonne(self, plateau, symbole):
        self.appels.append((plateau, symbole))
        return 4


def test_joueur_bot_delegue_son_choix_a_la_strategie_injectee():
    strategie = FausseStrategie()
    bot = JoueurBot("Bot", "O", strategie)
    plateau = Plateau()

    assert bot.choisir_colonne(plateau) == 4
    assert strategie.appels == [(plateau, "O")]


def test_la_fabrique_branche_la_bonne_strategie():
    facile = creer_joueur("ia_aleatoire", "Bot Facile", "O")
    malin = creer_joueur("ia_malin", "Bot Malin", "O")

    assert isinstance(facile.strategie, StrategieAleatoire)
    assert isinstance(malin.strategie, StrategieMaline)


def test_la_fabrique_garde_le_nom_et_le_symbole():
    joueur = creer_joueur("humain", "Alice", "X")

    assert joueur.nom == "Alice"
    assert joueur.symbole == "X"


def test_joueur_humain_renvoie_undo_quand_on_tape_u(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: " U ")
    joueur = JoueurHumain("Alice", "X")

    assert joueur.choisir_colonne(Plateau()) == "undo"


def test_joueur_humain_renvoie_le_numero_de_colonne(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    joueur = JoueurHumain("Alice", "X")

    assert joueur.choisir_colonne(Plateau()) == 3
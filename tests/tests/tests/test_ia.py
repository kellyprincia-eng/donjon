from plateau import Plateau
from strategies import StrategieAleatoire, StrategieMaline


def test_strategie_aleatoire_colonne_valide():
    plateau = Plateau()
    ia = StrategieAleatoire()
    colonne = ia.calculer_colonne(plateau, "O")

    assert colonne in range(7)


def test_strategie_maline_gagne_si_possible():
    plateau = Plateau()
    for col in range(3):
        plateau.placer_pion(col, "O")

    ia = StrategieMaline()
    assert ia.calculer_colonne(plateau, "O") == 3


def test_strategie_maline_bloque_adversaire():
    plateau = Plateau()
    for col in range(3):
        plateau.placer_pion(col, "X")

    ia = StrategieMaline()
    # L'IA ("O") doit bloquer l'alignement des "X" en colonne 3
    assert ia.calculer_colonne(plateau, "O") == 3
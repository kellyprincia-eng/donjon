import pytest
from plateau import Plateau


def test_placer_et_retirer_pion():
    plateau = Plateau()
    ligne = plateau.placer_pion(3, "X")

    assert ligne == 5
    assert plateau.grille[5][3] == "X"

    plateau.retirer_pion(3)
    assert plateau.grille[5][3] == "."


def test_colonne_pleine_leve_erreur():
    plateau = Plateau()
    for _ in range(6):
        plateau.placer_pion(0, "O")

    with pytest.raises(ValueError):
        plateau.placer_pion(0, "X")


def test_victoire_horizontale():
    plateau = Plateau()
    for col in range(4):
        plateau.placer_pion(col, "X")

    assert plateau.verifier_victoire("X") is True
    assert plateau.verifier_victoire("O") is False


def test_victoire_diagonale():
    plateau = Plateau()
    # Construction d'un escalier pour aligner 4 "O" en diagonale
    plateau.placer_pion(0, "O")

    plateau.placer_pion(1, "X")
    plateau.placer_pion(1, "O")

    plateau.placer_pion(2, "X")
    plateau.placer_pion(2, "X")
    plateau.placer_pion(2, "O")

    plateau.placer_pion(3, "X")
    plateau.placer_pion(3, "X")
    plateau.placer_pion(3, "X")
    plateau.placer_pion(3, "O")

    assert plateau.verifier_victoire("O") is True
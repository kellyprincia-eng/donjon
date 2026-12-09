import copy

import pytest
from plateau import Plateau
from strategies import StrategieAleatoire, StrategieMaline


def test_maline_prefere_gagner_plutot_que_bloquer():
    plateau = Plateau()
    for col in range(3):
        plateau.placer_pion(col, "O")  # "O" peut gagner en colonne 3
    for _ in range(3):
        plateau.placer_pion(6, "X")  # "X" peut gagner en colonne 6

    assert StrategieMaline().calculer_colonne(plateau, "O") == 3


def test_maline_laisse_le_plateau_intact_apres_ses_simulations():
    plateau = Plateau()
    for col in range(3):
        plateau.placer_pion(col, "X")
    grille_avant = copy.deepcopy(plateau.grille)

    StrategieMaline().calculer_colonne(plateau, "O")

    assert plateau.grille == grille_avant


def test_aleatoire_ne_choisit_jamais_une_colonne_pleine():
    plateau = Plateau()
    for _ in range(6):
        plateau.placer_pion(0, "X")  # colonne 0 pleine

    ia = StrategieAleatoire()
    for _ in range(100):
        assert ia.calculer_colonne(plateau, "O") != 0


@pytest.mark.parametrize("strategie", [StrategieAleatoire(), StrategieMaline()])
def test_plateau_plein_leve_erreur(strategie):
    plateau = Plateau()
    for colonne in range(Plateau.COLONNES):
        for _ in range(Plateau.LIGNES):
            plateau.placer_pion(colonne, "X")

    with pytest.raises(ValueError):
        strategie.calculer_colonne(plateau, "O")
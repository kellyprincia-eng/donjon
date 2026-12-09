import pytest
from plateau import Plateau


def remplir_colonne(plateau, colonne, symbole="X"):
    """Pose 6 pions dans une colonne pour la remplir complètement."""
    for _ in range(Plateau.LIGNES):
        plateau.placer_pion(colonne, symbole)


def test_victoire_verticale():
    plateau = Plateau()
    for _ in range(4):
        plateau.placer_pion(0, "X")

    assert plateau.verifier_victoire("X") is True


def test_trois_pions_alignes_ne_suffisent_pas():
    plateau = Plateau()
    for col in range(3):
        plateau.placer_pion(col, "X")

    assert plateau.verifier_victoire("X") is False


def test_victoire_diagonale_descendante():
    plateau = Plateau()
    # Des "O" servent de remplissage pour monter les "X" en escalier.
    # Les "X" finissent en (ligne 2, col 0), (3, 1), (4, 2), (5, 3) : une diagonale "\".
    for colonne, nb_remplissage in [(0, 3), (1, 2), (2, 1), (3, 0)]:
        for _ in range(nb_remplissage):
            plateau.placer_pion(colonne, "O")
        plateau.placer_pion(colonne, "X")

    assert plateau.verifier_victoire("X") is True
    assert plateau.verifier_victoire("O") is False


@pytest.mark.parametrize("colonne", [-1, 7])
def test_placer_hors_du_plateau_leve_erreur(colonne):
    plateau = Plateau()

    with pytest.raises(ValueError):
        plateau.placer_pion(colonne, "X")


@pytest.mark.parametrize("colonne", [-1, 7])
def test_retirer_hors_du_plateau_leve_erreur(colonne):
    plateau = Plateau()

    with pytest.raises(ValueError):
        plateau.retirer_pion(colonne)


def test_retirer_pion_colonne_vide_leve_erreur():
    plateau = Plateau()

    with pytest.raises(ValueError):
        plateau.retirer_pion(2)


def test_colonne_pleine_n_est_plus_disponible():
    plateau = Plateau()
    remplir_colonne(plateau, 0)

    assert plateau.colonnes_disponibles() == [1, 2, 3, 4, 5, 6]


def test_plateau_plein_quand_toutes_les_colonnes_sont_pleines():
    plateau = Plateau()
    assert plateau.est_plein() is False

    for colonne in range(Plateau.COLONNES):
        remplir_colonne(plateau, colonne)

    assert plateau.est_plein() is True
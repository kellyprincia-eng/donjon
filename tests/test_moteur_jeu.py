import pytest
from facade import MoteurJeu

# Chaque chaîne décrit une colonne, de bas en haut. Cette grille est pleine
# et ne contient aucun alignement de 4 pions : c'est donc un match nul.
COLONNES_MATCH_NUL = [
    "XOXOXO", "XOXOXO", "XOXOXO", "OXOXOX", "XOXOXO", "XOXOXO", "XOXOXO",
]


def test_coup_refuse_n_entre_pas_dans_l_historique():
    moteur = MoteurJeu()
    for _ in range(6):
        moteur.jouer_coup(0, "X")  # remplit la colonne 0

    with pytest.raises(ValueError):
        moteur.jouer_coup(0, "O")  # 7e pion : refusé

    assert len(moteur.historique) == 6


def test_annulation_de_plusieurs_coups_dans_l_ordre_inverse():
    moteur = MoteurJeu()
    moteur.jouer_coup(0, "X")
    moteur.jouer_coup(1, "O")
    moteur.jouer_coup(0, "X")

    moteur.annuler_dernier_coup()  # retire le X du dessus de la colonne 0
    assert moteur.plateau.grille[4][0] == "."
    assert moteur.plateau.grille[5][0] == "X"

    moteur.annuler_dernier_coup()  # retire le O de la colonne 1
    assert moteur.plateau.grille[5][1] == "."
    assert moteur.plateau.grille[5][0] == "X"


def test_rejouer_apres_une_annulation():
    moteur = MoteurJeu()
    moteur.jouer_coup(3, "X")
    moteur.annuler_dernier_coup()
    moteur.jouer_coup(3, "O")

    assert moteur.plateau.grille[5][3] == "O"


def test_etat_partie_nul_quand_la_grille_est_pleine_sans_vainqueur():
    moteur = MoteurJeu()
    for colonne, contenu in enumerate(COLONNES_MATCH_NUL):
        for symbole in contenu:
            moteur.jouer_coup(colonne, symbole)

    assert moteur.etat_partie("X") == "nul"
    assert moteur.etat_partie("O") == "nul"
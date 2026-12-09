import pytest
from fabriques import creer_joueur, JoueurHumain, JoueurBot
from facade import MoteurJeu


def test_creer_joueurs_valides():
    j1 = creer_joueur("humain", "Alice", "X")
    j2 = creer_joueur("ia_malin", "Bot", "O")

    assert isinstance(j1, JoueurHumain)
    assert isinstance(j2, JoueurBot)
    assert j2.nom == "Bot"


def test_creer_joueur_inconnu_leve_erreur():
    with pytest.raises(ValueError):
        creer_joueur("ia_impossible", "Boss", "O")


def test_moteur_jeu_coup_et_annulation():
    moteur = MoteurJeu()
    moteur.jouer_coup(3, "X")
    assert moteur.plateau.grille[5][3] == "X"

    moteur.annuler_dernier_coup()
    assert moteur.plateau.grille[5][3] == "."


def test_moteur_jeu_annulation_vide_leve_erreur():
    moteur = MoteurJeu()
    with pytest.raises(ValueError):
        moteur.annuler_dernier_coup()


def test_moteur_jeu_detection_victoire():
    moteur = MoteurJeu()
    for col in range(4):
        assert moteur.etat_partie("X") == "en_cours"
        moteur.jouer_coup(col, "X")

    assert moteur.etat_partie("X") == "victoire"
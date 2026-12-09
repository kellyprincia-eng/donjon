from plateau import Plateau
from commandes import CommandeCoup


def test_executer_et_annuler_commande():
    plateau = Plateau()
    cmd = CommandeCoup(plateau, 2, "X")

    cmd.executer()
    assert plateau.grille[5][2] == "X"

    cmd.annuler()
    assert plateau.grille[5][2] == "."


def test_historique_commandes_lifo():
    plateau = Plateau()
    historique = []

    cmd1 = CommandeCoup(plateau, 0, "X")
    cmd1.executer()
    historique.append(cmd1)

    cmd2 = CommandeCoup(plateau, 0, "O")
    cmd2.executer()
    historique.append(cmd2)

    assert plateau.grille[5][0] == "X"
    assert plateau.grille[4][0] == "O"

    # Annulation du dernier coup joué (O)
    historique.pop().annuler()
    assert plateau.grille[5][0] == "X"
    assert plateau.grille[4][0] == "."
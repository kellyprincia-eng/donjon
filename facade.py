from plateau import Plateau
from commandes import CommandeCoup


class MoteurJeu:
    """Façade qui centralise le déroulement d'une partie pour l'interface."""

    def __init__(self):
        self.plateau = Plateau()
        self.historique = []

    def jouer_coup(self, colonne, symbole):
        commande = CommandeCoup(self.plateau, colonne, symbole)
        commande.executer()
        self.historique.append(commande)

    def annuler_dernier_coup(self):
        if not self.historique:
            raise ValueError("Aucun coup à annuler.")
        derniere_commande = self.historique.pop()
        derniere_commande.annuler()

    def etat_partie(self, symbole):
        if self.plateau.verifier_victoire(symbole):
            return "victoire"
        if self.plateau.est_plein():
            return "nul"
        return "en_cours"
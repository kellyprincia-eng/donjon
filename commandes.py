class CommandeCoup:
    """Encapsule l'action de poser un pion pour pouvoir l'annuler."""

    def __init__(self, plateau, colonne, symbole):
        self.plateau = plateau
        self.colonne = colonne
        self.symbole = symbole

    def executer(self):
        self.plateau.placer_pion(self.colonne, self.symbole)

    def annuler(self):
        self.plateau.retirer_pion(self.colonne)
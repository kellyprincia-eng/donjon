class Plateau:
    """Représente la grille du Puissance 4 et ses règles de base."""

    LIGNES = 6
    COLONNES = 7

    def __init__(self):
        self.grille = [["." for _ in range(self.COLONNES)] for _ in range(self.LIGNES)]

    def placer_pion(self, colonne, symbole):
        if colonne < 0 or colonne >= self.COLONNES:
            raise ValueError("Numéro de colonne invalide.")

        for ligne in range(self.LIGNES - 1, -1, -1):
            if self.grille[ligne][colonne] == ".":
                self.grille[ligne][colonne] = symbole
                return ligne

        raise ValueError("Cette colonne est déjà pleine.")

    def retirer_pion(self, colonne):
        """Retire le pion le plus haut d'une colonne (utile pour annuler un coup)."""
        if colonne < 0 or colonne >= self.COLONNES:
            raise ValueError("Numéro de colonne invalide.")

        for ligne in range(self.LIGNES):
            if self.grille[ligne][colonne] != ".":
                self.grille[ligne][colonne] = "."
                return

        raise ValueError("Aucun pion à retirer dans cette colonne.")

    def colonnes_disponibles(self):
        return [col for col in range(self.COLONNES) if self.grille[0][col] == "."]

    def est_plein(self):
        return len(self.colonnes_disponibles()) == 0

    def verifier_victoire(self, symbole):
        # Vérification horizontale
        for l in range(self.LIGNES):
            for c in range(self.COLONNES - 3):
                if all(self.grille[l][c + i] == symbole for i in range(4)):
                    return True

        # Vérification verticale
        for l in range(self.LIGNES - 3):
            for c in range(self.COLONNES):
                if all(self.grille[l + i][c] == symbole for i in range(4)):
                    return True

        # Diagonale descendante (\)
        for l in range(self.LIGNES - 3):
            for c in range(self.COLONNES - 3):
                if all(self.grille[l + i][c + i] == symbole for i in range(4)):
                    return True

        # Diagonale montante (/)
        for l in range(3, self.LIGNES):
            for c in range(self.COLONNES - 3):
                if all(self.grille[l - i][c + i] == symbole for i in range(4)):
                    return True

        return False
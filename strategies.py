import random
from abc import ABC, abstractmethod


class StrategieIA(ABC):
    """Interface commune pour les différentes intelligences artificielles."""

    @abstractmethod
    def calculer_colonne(self, plateau, symbole):
        ...


class StrategieAleatoire(StrategieIA):
    """Choisit une colonne disponible au hasard."""

    def calculer_colonne(self, plateau, symbole):
        disponibles = plateau.colonnes_disponibles()
        if not disponibles:
            raise ValueError("Aucune colonne disponible.")
        return random.choice(disponibles)


class StrategieMaline(StrategieIA):
    """Tente de gagner immédiatement, sinon bloque l'adversaire."""

    def calculer_colonne(self, plateau, symbole):
        disponibles = plateau.colonnes_disponibles()
        if not disponibles:
            raise ValueError("Aucune colonne disponible.")

        adversaire = "O" if symbole == "X" else "X"

        # 1. Vérifier si l'IA peut gagner sur ce coup
        for col in disponibles:
            plateau.placer_pion(col, symbole)
            gagne = plateau.verifier_victoire(symbole)
            plateau.retirer_pion(col)
            if gagne:
                return col

        # 2. Vérifier si l'adversaire peut gagner au prochain tour et le bloquer
        for col in disponibles:
            plateau.placer_pion(col, adversaire)
            adversaire_gagne = plateau.verifier_victoire(adversaire)
            plateau.retirer_pion(col)
            if adversaire_gagne:
                return col

        # 3. Sinon, jouer au hasard
        return random.choice(disponibles)
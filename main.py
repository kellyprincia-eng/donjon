from fabriques import creer_joueur, JoueurBot
from facade import MoteurJeu


def afficher_plateau(plateau):
    print("\n  0 1 2 3 4 5 6")
    for ligne in plateau.grille:
        print("| " + " ".join(ligne) + " |")
    print("-" * 17)


def choisir_adversaire():
    print("=== PUISSANCE 4 ===")
    print("1. Jouer contre un ami (2 joueurs)")
    print("2. Jouer contre l'IA (Facile)")
    print("3. Jouer contre l'IA (Maline)")

    choix = input("Votre choix (1-3) : ").strip()
    if choix == "1":
        return creer_joueur("humain", "Joueur 2", "O")
    if choix == "3":
        return creer_joueur("ia_malin", "Bot Malin", "O")
    return creer_joueur("ia_aleatoire", "Bot Facile", "O")


def lancer_partie():
    moteur = MoteurJeu()
    joueur1 = creer_joueur("humain", "Joueur 1", "X")
    joueur2 = choisir_adversaire()
    joueurs = [joueur1, joueur2]
    tour = 0

    while True:
        afficher_plateau(moteur.plateau)
        joueur_actuel = joueurs[tour % 2]

        try:
            action = joueur_actuel.choisir_colonne(moteur.plateau)

            if action == "undo":
                # Contre un bot, on annule le coup du bot ET celui du joueur
                if isinstance(joueur2, JoueurBot) and len(moteur.historique) >= 2:
                    moteur.annuler_dernier_coup()
                    moteur.annuler_dernier_coup()
                else:
                    moteur.annuler_dernier_coup()
                    tour -= 1
                print("Dernier coup annulé.")
                continue

            if isinstance(joueur_actuel, JoueurBot):
                print(f"{joueur_actuel.nom} joue dans la colonne {action}.")

            moteur.jouer_coup(action, joueur_actuel.symbole)

            etat = moteur.etat_partie(joueur_actuel.symbole)
            if etat == "victoire":
                afficher_plateau(moteur.plateau)
                print(f"Victoire de {joueur_actuel.nom} ({joueur_actuel.symbole}) !")
                break
            if etat == "nul":
                afficher_plateau(moteur.plateau)
                print("Match nul ! La grille est pleine.")
                break

            tour += 1

        except ValueError as erreur:
            print(f"Action impossible : {erreur}")


if __name__ == "__main__":
    lancer_partie()
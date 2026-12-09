# Puissance 4 — Projet POO & Design Patterns

**Binôme :** Marc Steve & Kelly-Princia

## Présentation du jeu
Jeu de Puissance 4 en ligne de commande opposant un joueur humain à un autre joueur ou à une intelligence artificielle. Le joueur peut annuler son dernier coup à tout moment et affronter différents niveaux de difficulté. L'architecture sépare strictement les règles du jeu de l'affichage terminal pour permettre les tests unitaires avec `pytest`.

## Lancer le jeu

```bash
python main.py
```

Au démarrage, on choisit son adversaire : un ami (1), l'IA facile (2) ou l'IA maline (3). Le joueur 1 joue les `X` et commence. On joue en tapant le numéro de colonne (de 0 à 6). La touche `u` annule le dernier coup ; contre une IA, le coup de l'IA et celui du joueur sont annulés ensemble.

## Lancer les tests

```bash
pip install pytest
pytest
```

Les tests se trouvent dans le dossier `tests/`. Ils portent sur la logique du jeu (plateau, commandes, moteur, fabrique, IA) et non sur l'affichage.

## Structure du projet

| Fichier | Rôle |
| --- | --- |
| `main.py` | Interface terminal : affichage de la grille, saisie, boucle de partie |
| `plateau.py` | `Plateau` : grille de 6 lignes et 7 colonnes, pose et retrait de pions, détection de victoire |
| `commandes.py` | `CommandeCoup` : un coup que l'on peut exécuter puis annuler |
| `facade.py` | `MoteurJeu` : point d'entrée pour jouer un coup, l'annuler et connaître l'état de la partie |
| `fabriques.py` | `Joueur`, `JoueurHumain`, `JoueurBot` et la fabrique `creer_joueur` |
| `strategies.py` | `StrategieIA`, `StrategieAleatoire` et `StrategieMaline` |
| `tests/` | Tests `pytest` |

## Design patterns utilisés

| Pattern | Famille | Où dans le code | Pourquoi |
| --- | --- | --- | --- |
| Fabrique simple (avec registre) | Création | `fabriques.py` (`creer_joueur`) | Créer un joueur humain, une IA aléatoire ou une IA maline à partir d'un nom, sans que `main.py` connaisse les classes concrètes |
| Strategy | Comportement | `strategies.py`, `JoueurBot` | Changer l'algorithme de l'IA sans modifier le joueur |
| Command | Comportement | `commandes.py`, `MoteurJeu` | Annuler les coups dans l'ordre inverse |
| Facade | Structure | `facade.py` | Donner à l'interface une porte d'entrée unique vers le moteur |

Le problème rencontré, la justification et le coût de chaque pattern sont détaillés dans le rapport : [Rapport.pdf](Rapport.pdf).

## Diagramme de classes (v2)

La fabrique est représentée par le module `fabriques` (la fonction `creer_joueur` et son registre de types).

```mermaid
classDiagram
    class MoteurJeu {
        +plateau: Plateau
        +historique: list
        +jouer_coup(colonne, symbole)
        +annuler_dernier_coup()
        +etat_partie(symbole) str
    }

    class Plateau {
        +LIGNES: int
        +COLONNES: int
        +grille: list
        +placer_pion(colonne, symbole) int
        +retirer_pion(colonne)
        +colonnes_disponibles() list
        +est_plein() bool
        +verifier_victoire(symbole) bool
    }

    class CommandeCoup {
        -plateau: Plateau
        -colonne: int
        -symbole: str
        +executer()
        +annuler()
    }

    class fabriques {
        <<Fabrique>>
        +creer_joueur(type_joueur, nom, symbole) Joueur
    }

    class Joueur {
        <<abstract>>
        +nom: str
        +symbole: str
        +choisir_colonne(plateau)*
    }

    class JoueurHumain {
        +choisir_colonne(plateau)
    }

    class JoueurBot {
        -strategie: StrategieIA
        +choisir_colonne(plateau)
    }

    class StrategieIA {
        <<abstract>>
        +calculer_colonne(plateau, symbole)*
    }

    class StrategieAleatoire {
        +calculer_colonne(plateau, symbole)
    }

    class StrategieMaline {
        +calculer_colonne(plateau, symbole)
    }

    MoteurJeu --> Plateau
    MoteurJeu ..> CommandeCoup : crée
    CommandeCoup --> Plateau
    fabriques ..> Joueur : crée
    Joueur <|-- JoueurHumain
    Joueur <|-- JoueurBot
    JoueurBot --> StrategieIA
    StrategieIA <|-- StrategieAleatoire
    StrategieIA <|-- StrategieMaline
    StrategieIA ..> Plateau
```

## Diagramme de séquence : jouer puis annuler un coup

```mermaid
sequenceDiagram
    participant main as main.py
    participant moteur as MoteurJeu
    participant cmd as CommandeCoup
    participant plateau as Plateau

    main->>moteur: jouer_coup(3, "X")
    moteur->>cmd: CommandeCoup(plateau, 3, "X")
    moteur->>cmd: executer()
    cmd->>plateau: placer_pion(3, "X")
    plateau-->>cmd: ligne = 5
    moteur->>moteur: historique.append(cmd)

    main->>moteur: annuler_dernier_coup()
    moteur->>moteur: historique.pop()
    moteur->>cmd: annuler()
    cmd->>plateau: retirer_pion(3)
```

## Diagramme de séquence : le tour d'un bot

```mermaid
sequenceDiagram
    participant main as main.py
    participant bot as JoueurBot
    participant strat as StrategieMaline
    participant plateau as Plateau
    participant moteur as MoteurJeu
    participant cmd as CommandeCoup

    main->>bot: choisir_colonne(plateau)
    bot->>strat: calculer_colonne(plateau, "O")
    loop pour chaque colonne disponible
        strat->>plateau: placer_pion, verifier_victoire, retirer_pion
    end
    strat-->>bot: colonne
    bot-->>main: colonne
    main->>moteur: jouer_coup(colonne, "O")
    moteur->>cmd: executer()
    cmd->>plateau: placer_pion(colonne, "O")
    main->>moteur: etat_partie("O")
    moteur-->>main: "en_cours", "victoire" ou "nul"
```
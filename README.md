# Puissance 4 — Projet POO & Design Patterns

**Binôme :** Marc Steve & Kelly

## Présentation du jeu
Jeu de Puissance 4 en ligne de commande opposant un joueur humain à un autre joueur ou à une intelligence artificielle. Le joueur peut annuler son dernier coup à tout moment et affronter différents niveaux de difficulté. L'architecture sépare strictement les règles du jeu de l'affichage terminal pour permettre les tests unitaires avec `pytest`.

## Diagramme de classes (v1)

```mermaid
classDiagram
    class MoteurJeu {
        -plateau: Plateau
        -historique: list
        +jouer_coup(colonne, symbole)
        +annuler_dernier_coup()
        +etat_partie()
    }

    class Plateau {
        +grille: list
        +placer_pion(colonne, symbole)
        +retirer_pion(colonne)
        +verifier_victoire(symbole)
        +est_plein()
    }

    class CommandeCoup {
        -plateau: Plateau
        -colonne: int
        -symbole: str
        +executer()
        +annuler()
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
    MoteurJeu --> CommandeCoup
    MoteurJeu --> Joueur
    CommandeCoup --> Plateau
    Joueur <|-- JoueurHumain
    Joueur <|-- JoueurBot
    JoueurBot --> StrategieIA
    StrategieIA <|-- StrategieAleatoire
    StrategieIA <|-- StrategieMaline
```

## Diagramme de séquence : jouer puis annuler un coup

```mermaid
sequenceDiagram
    participant main as main.py
    participant moteur as moteur: MoteurJeu
    participant cmd as cmd: CommandeCoup
    participant plateau as plateau: Plateau

    main->>moteur: jouer_coup(3, "X")
    moteur->>cmd: CommandeCoup(plateau, 3, "X")
    moteur->>cmd: executer()
    cmd->>plateau: placer_pion(3, "X")
    plateau-->>cmd: ligne = 5
    cmd-->>moteur: 
    moteur-->>main: 

    main->>moteur: annuler_dernier_coup()
    moteur->>cmd: annuler()
    cmd->>plateau: retirer_pion(3)
    plateau-->>cmd: 
    cmd-->>moteur: 
    moteur-->>main: 
```
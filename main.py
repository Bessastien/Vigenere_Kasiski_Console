import os
from commun.regles import (
    afficher_regles_generales,
    afficher_regles_chiffrement,
    afficher_regles_dechiffrement,
    afficher_regles_kasiski
)
from commun.style import titre, menu, erreur, succes, info, prompt


def menu_regles():
    """
    Affiche le menu des règles et gère les choix de l'utilisateur.
    """
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(titre("\n\t=== Menu des Règles ===\n"))
        print(menu("  1. Règles générales"))
        print(menu("  2. Règles du chiffrement"))
        print(menu("  3. Règles du déchiffrement"))
        print(menu("  4. Règles de l'analyse de Kasiski"))
        print(menu("  5. Retour au menu principal"))
        
        try:
            choix = int(input("\n  Votre choix (1-5) : "))
            
            if choix == 1:
                afficher_regles_generales()
            elif choix == 2:
                afficher_regles_chiffrement()
            elif choix == 3:
                afficher_regles_dechiffrement()
            elif choix == 4:
                afficher_regles_kasiski()
            elif choix == 5:
                menu_principal()
            else:
                print("\nChoix invalide. Appuyez sur Entrée pour continuer...")
                input()
                
        except ValueError:
            print(erreur("\nVeuillez entrer un nombre valide."))
            input(prompt("\nAppuyez sur Entrée pour continuer..."))


def menu_principal():
    """
    Affiche le menu principal et gère les choix de l'utilisateur.
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    print(titre("\n\t=== Menu Principal ===\n"))
    print(menu("  1. Chiffrement de Vigenère"))
    print(menu("  2. Déchiffrement de Vigenère"))
    print(menu("  3. Analyse Kasiski"))
    print(menu("  4. Règles et aide"))
    print(menu("  5. Quitter"))
    
    choix: int
    choix = int(input(f"  Veuillez entrer 1, 2, 3, 4 ou 5\n -> "))

    if choix == 1:
        from vigenere.chiffrement import lancer_chiffrement_vigenere
        lancer_chiffrement_vigenere()
    elif choix == 2:
        from vigenere.dechiffrement import lancer_dechiffrement_vigenere
        lancer_dechiffrement_vigenere()
    elif choix == 3:
        from kasiski.kasiski import lancer_kasiski
        lancer_kasiski()
    elif choix == 4:
        menu_regles()
    elif choix == 5:
        print(succes("\nAu revoir !"))
        exit(0)
    else:
        print("Choix invalide. Veuillez réessayer.")
        menu_principal()


if __name__ == "__main__":
    menu_principal()
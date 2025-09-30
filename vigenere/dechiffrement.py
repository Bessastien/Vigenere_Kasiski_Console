import sys
import os
import main
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from commun.outils import CARACTERES_ACCEPTES, valide_saisie, demander_entree
from commun.style import titre, erreur, succes, prompt


def dechiffrement(texte: str, cle: str) -> str:
    """
    Déchiffre un texte en utilisant le déchiffrement de Vigenère
    qui prend en compte tous les caractères acceptés (lettres, chiffres, ponctuation basique).

    Args:
        texte (str): Le texte chiffré à déchiffrer
        cle (str): La clé de déchiffrement

    Returns:
        str: Le texte déchiffré
    
    Raises:
        ValueError: Si le texte ou la clé contiennent des caractères non autorisés
    """
    taille_alphabet = len(CARACTERES_ACCEPTES)
    texte_dechiffre = ""
    position_cle = 0

    for caractere in texte:
        # Trouver la position du caractère dans notre alphabet personnalisé
        try:
            pos_texte = CARACTERES_ACCEPTES.index(caractere)
            pos_cle = CARACTERES_ACCEPTES.index(cle[position_cle % len(cle)])
            
            # Pour déchiffrer, on soustrait au lieu d'additionner
            nouvelle_pos = (pos_texte - pos_cle) % taille_alphabet
            caractere_dechiffre = CARACTERES_ACCEPTES[nouvelle_pos]
            
            position_cle += 1
        except ValueError:
            # Si le caractère n'est pas dans notre liste (ne devrait pas arriver grâce à texte_valide)
            caractere_dechiffre = caractere
            
        texte_dechiffre += caractere_dechiffre
            
    return texte_dechiffre


def lancer_dechiffrement_vigenere():
    """
    Demande à l'utilisateur le texte chiffré et la clé pour le déchiffrement de Vigenère,
    puis affiche le texte déchiffré.
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    
    try:
        texte = demander_entree("Déchiffrement de Vigenère", "Entrez le texte à déchiffrer")
        cle = valide_saisie(input("Entrez la clé de déchiffrement : "))

        texte_dechiffre = dechiffrement(texte, cle)
        print(succes(f"\nTexte déchiffré : {texte_dechiffre}"))
    except (ValueError, FileNotFoundError) as e:
        print(erreur(f"\n{e}"))

    menuprincipale = input(prompt("\nAppuyez sur la touche entrée pour revenir au menu principal "))
    main.menu_principal()
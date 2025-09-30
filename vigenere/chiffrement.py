import sys
import os
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from commun.outils import CARACTERES_ACCEPTES, valide_saisie, demander_entree
from commun.style import titre, erreur, succes, prompt
import main


def chiffrement(texte: str, cle: str) -> str:
    """
    Chiffre un texte en utilisant une version améliorée du chiffrement de Vigenère
    qui prend en compte tous les caractères acceptés (lettres, chiffres, ponctuation basique).

    Args:
        texte (str): Le texte à chiffrer
        cle (str): La clé de chiffrement

    Returns:
        str: Le texte chiffré
    
    Raises:
        ValueError: Si le texte ou la clé contiennent des caractères non autorisés
    """
    taille_alphabet = len(CARACTERES_ACCEPTES)
    texte_chiffre = ""
    position_cle = 0

    for caractere in texte:
        # Trouver la position du caractère dans notre alphabet personnalisé
        try:
            pos_texte = CARACTERES_ACCEPTES.index(caractere)
            pos_cle = CARACTERES_ACCEPTES.index(cle[position_cle % len(cle)])
            
            # Appliquer le chiffrement sur toute la plage de caractères
            nouvelle_pos = (pos_texte + pos_cle) % taille_alphabet
            caractere_chiffre = CARACTERES_ACCEPTES[nouvelle_pos]
            
            position_cle += 1
        except ValueError:
            # Si le caractère n'est pas dans notre liste (ne devrait pas arriver grâce à texte_valide)
            caractere_chiffre = caractere
            
        texte_chiffre += caractere_chiffre
            
    return texte_chiffre
    

def lancer_chiffrement_vigenere():
    """
    Demande à l'utilisateur le texte et la clé pour le chiffrement de Vigenère,
    puis affiche le texte chiffré.
    """
    os.system('cls' if os.name == 'nt' else 'clear')
    
    try:
        texte = demander_entree("Chiffrement de Vigenère", "Entrez le texte à chiffrer")
        cle = valide_saisie(input("Entrez la clé de chiffrement : "))

        texte_chiffre = chiffrement(texte, cle)
        print(succes(f"\nTexte chiffré : {texte_chiffre}"))
    except (ValueError, FileNotFoundError) as e:
        print(erreur(f"\n{e}"))

    menuprincipale = input(prompt("\nAppuyez sur la touche entrée pour revenir au menu principal "))
    main.menu_principal()
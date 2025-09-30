from commun.style import titre, menu, erreur, succes, prompt, info

## Liste des caractères acceptés dans l'ordre pour le chiffrement
CARACTERES_ACCEPTES = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!?.,:' \n"


def lire_fichier(chemin: str) -> str:
    """
    Lit un fichier texte et retourne son contenu.

    Args:
        chemin (str): Le chemin vers le fichier à lire

    Returns:
        str: Le contenu du fichier

    Raises:
        FileNotFoundError: Si le fichier n'existe pas
        ValueError: Si le fichier contient des caractères non autorisés
    """
    try:
        with open(chemin, 'r', encoding='utf-8') as f:
            contenu = f.read()
            valide_saisie(contenu)  # Vérifie que le contenu est valide
            return contenu
    except FileNotFoundError:
        raise FileNotFoundError(f"Le fichier {chemin} n'existe pas.")


def demander_entree(titre_texte: str, message: str = "") -> str:
    """
    Demande à l'utilisateur de choisir entre saisie directe ou lecture de fichier.

    Args:
        titre_texte (str): Le titre de l'opération en cours
        message (str): Message optionnel à afficher pour la saisie

    Returns:
        str: Le texte saisi ou lu du fichier

    Raises:
        ValueError: Si la saisie ou le fichier contient des caractères non autorisés
        FileNotFoundError: Si le fichier spécifié n'existe pas
    """
    print(titre(f"\n=== {titre_texte} ==="))
    print(menu("1. Saisir le texte"))
    print(menu("2. Lire depuis un fichier"))
    choix = input(prompt("\nVotre choix (1-2) : "))

    texte = ""
    if choix == "1":
        texte = input(f"\n{message if message else 'Entrez votre texte'} : ")
    elif choix == "2":
        chemin = input("\nEntrez le chemin du fichier : ")
        texte = lire_fichier(chemin)
    else:
        raise ValueError("Choix invalide")
    
    return valide_saisie(texte)


def valide_saisie(message: str) -> str:
    """
    Effectue une saisie sécurisée en vérifiant la validité des caractères.
    Verifie que c'est non vide et que tous les caracteres sont dans CARACTERES_ACCEPTES.

    Args:
        message (str): Le message à vérifier

    Returns:
        str: La chaîne validée

    Raises:
        ValueError: Si le message est vide ou contient des caractères non autorisés
    """
    if not message:
        raise ValueError("La saisie ne peut pas être vide.")
    
    for car in message:
        if car not in CARACTERES_ACCEPTES:
            raise ValueError(f"Le message contient un caractère non autorisé : '{car}'")
    
    return message
  
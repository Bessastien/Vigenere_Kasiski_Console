from colorama import init, Fore, Back, Style

# Initialiser colorama pour la compatibilité multi-plateformes
init()

# Couleurs pour différents types de messages
TITRE = Fore.CYAN + Style.BRIGHT
MENU = Fore.MAGENTA
ERREUR = Fore.RED + Style.BRIGHT
SUCCES = Fore.GREEN + Style.BRIGHT
INFO = Fore.YELLOW
PROMPT = Fore.BLUE + Style.BRIGHT
RESET = Style.RESET_ALL

def titre(texte: str) -> str:
    """Retourne le texte formaté comme un titre."""
    return f"{TITRE}{texte}{RESET}"

def menu(texte: str) -> str:
    """Retourne le texte formaté comme une option de menu."""
    return f"{MENU}{texte}{RESET}"

def erreur(texte: str) -> str:
    """Retourne le texte formaté comme une erreur."""
    return f"{ERREUR}Erreur : {texte}{RESET}"

def succes(texte: str) -> str:
    """Retourne le texte formaté comme un succès."""
    return f"{SUCCES}{texte}{RESET}"

def info(texte: str) -> str:
    """Retourne le texte formaté comme une information."""
    return f"{INFO}{texte}{RESET}"

def prompt(texte: str) -> str:
    """Retourne le texte formaté comme une invite de saisie."""
    return f"{PROMPT}{texte}{RESET}"
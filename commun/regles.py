def afficher_regles_chiffrement() -> None:
    """Affiche les règles et explications pour le chiffrement de Vigenère."""
    print("\n=== Règles du Chiffrement de Vigenère ===")
    print("\nDescription :")
    print("  Le chiffrement de Vigenère est une méthode de chiffrement polyalphabétique")
    print("  qui utilise une clé pour chiffrer le message. Chaque lettre de la clé")
    print("  détermine un décalage différent dans l'alphabet.")
    
    print("\nCaractères acceptés :")
    print("  - Lettres majuscules et minuscules (A-Z, a-z)")
    print("  - Chiffres (0-9)")
    print("  - Ponctuation basique (!?.,:' )")
    
    print("\nRègles importantes :")
    print("  1. La clé ne doit pas être vide")
    print("  2. La clé est répétée pour couvrir tout le message")
    print("  3. Les caractères non listés ci-dessus ne sont pas acceptés")
    print("  4. La casse (majuscules/minuscules) est préservée")
    
    input("\nAppuyez sur Entrée pour continuer...")


def afficher_regles_dechiffrement() -> None:
    """Affiche les règles et explications pour le déchiffrement de Vigenère."""
    print("\n=== Règles du Déchiffrement de Vigenère ===")
    print("\nPrérequis :")
    print("  Pour déchiffrer un message, vous devez connaître la clé exacte")
    print("  qui a été utilisée pour le chiffrement.")
    
    print("\nRègles importantes :")
    print("  1. La clé doit être identique à celle du chiffrement")
    print("  2. Les caractères acceptés sont les mêmes que pour le chiffrement")
    print("  3. Le texte chiffré doit contenir uniquement des caractères valides")
    
    print("\nConseil :")
    print("  Si le texte déchiffré semble incorrect, vérifiez que vous utilisez")
    print("  la bonne clé et que le texte chiffré n'a pas été altéré.")
    
    input("\nAppuyez sur Entrée pour continuer...")


def afficher_regles_kasiski() -> None:
    """Affiche les règles et explications pour l'analyse de Kasiski."""
    print("\n=== Règles de l'Analyse de Kasiski ===")
    print("\nDescription :")
    print("  L'analyse de Kasiski est une méthode pour trouver la longueur probable")
    print("  de la clé utilisée dans un chiffrement de Vigenère.")
    
    print("\nFonctionnement :")
    print("  1. Recherche des répétitions dans le texte chiffré")
    print("  2. Calcul des distances entre les répétitions")
    print("  3. Analyse des facteurs communs de ces distances")
    
    print("\nLimites :")
    print("  - Nécessite un texte suffisamment long")
    print("  - Plus efficace avec des textes en langage naturel")
    print("  - Peut donner plusieurs résultats possibles")
    print("  - Peut échouer si le texte est trop court ou trop aléatoire")
    
    input("\nAppuyez sur Entrée pour continuer...")


def afficher_regles_generales() -> None:
    """Affiche les règles générales du programme."""
    print("\n=== Règles Générales ===")
    print("\nMode d'entrée :")
    print("  1. Saisie directe : tapez votre texte dans le terminal")
    print("  2. Fichier texte : spécifiez le chemin d'un fichier .txt")
    
    print("\nFormat des entrées :")
    print("  - Les textes peuvent contenir des lettres, chiffres et ponctuation basique")
    print("  - Les fichiers doivent être en encodage UTF-8")
    print("  - Les espaces et retours à la ligne sont préservés")
    
    print("\nConseils d'utilisation :")
    print("  - Gardez une copie de votre clé dans un endroit sûr")
    print("  - Pour les longs textes, préférez l'utilisation de fichiers")
    print("  - Vérifiez toujours que le texte déchiffré est correct")
    
    input("\nAppuyez sur Entrée pour continuer...")
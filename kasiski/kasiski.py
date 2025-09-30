import sys
import os
from pathlib import Path
from math import gcd
from typing import List, Dict, Set, Union, Optional, Tuple
sys.path.append(str(Path(__file__).parent.parent))
from commun.outils import valide_saisie, demander_entree
from commun.style import titre, erreur, succes, info, prompt
import main


class Repetition:
    """Classe représentant une répétition trouvée dans le texte."""
    def __init__(self, fragment: str, positions: List[int]):
        self.fragment = fragment
        self.positions = positions
        self.taille = len(fragment)
        self.distances = self._calculer_distances()
        
    def _calculer_distances(self) -> List[int]:
        """Calcule les distances entre les occurrences consécutives."""
        return [self.positions[i+1] - self.positions[i] 
                for i in range(len(self.positions)-1)]

    def __lt__(self, other):
        """Pour trier les répétitions par taille décroissante."""
        return self.taille > other.taille


def trouver_repetitions(texte: str, taille_min: int = 3) -> List[Repetition]:
    """
    Trouve toutes les répétitions de fragments dans le texte.

    Args:
        texte (str): Le texte à analyser
        taille_min (int): Taille minimale des fragments à considérer

    Returns:
        List[Repetition]: Liste des répétitions trouvées, triée par taille décroissante
    """
    repetitions = []
    longueur = len(texte)
    
    # Pour chaque taille possible de fragment
    for taille in range(taille_min, min(longueur, 10)):
        fragments: Dict[str, List[int]] = {}
        
        # Pour chaque position possible de début de fragment
        for i in range(longueur - taille + 1):
            fragment = texte[i:i + taille]
            if fragment.isalpha():  # Ne considérer que les fragments de lettres
                if fragment in fragments:
                    fragments[fragment].append(i)
                else:
                    fragments[fragment] = [i]
        
        # Ajouter les fragments qui se répètent
        for fragment, positions in fragments.items():
            if len(positions) > 1:
                repetitions.append(Repetition(fragment, positions))
    
    return sorted(repetitions)  # Tri par taille décroissante


def pgcd_multiple(nombres: List[int]) -> int:
    """Calcule le PGCD de plusieurs nombres."""
    if not nombres:
        return 1
    resultat = nombres[0]
    for n in nombres[1:]:
        resultat = gcd(resultat, n)
    return resultat


def analyser_kasiski(texte: str) -> Union[List[int], str]:
    """
    Implémente l'algorithme de Kasiski pour trouver la taille probable de la clé.

    Args:
        texte (str): Le texte chiffré à analyser

    Returns:
        Union[List[int], str]: Liste des tailles probables de clé ou "?" si aucune hypothèse
    """
    try:
        # Validation du texte
        texte = valide_saisie(texte)
        
        # 1. Trouver les répétitions
        repetitions = trouver_repetitions(texte)
        
        # 2. Si aucune répétition trouvée, retourner "?"
        if not repetitions:
            return "?"
            
        # 3. Initialiser les candidats avec les diviseurs de la première répétition
        candidats = set()
        for distance in repetitions[0].distances:
            # Trouver tous les diviseurs possibles
            for i in range(2, distance + 1):
                if distance % i == 0:
                    candidats.add(i)
        
        if not candidats:
            return "?"
            
        # 4. Pour chaque répétition suivante
        for repetition in repetitions[1:]:
            temp = set()
            
            # Pour chaque distance dans la répétition courante
            for distance in repetition.distances:
                # Pour chaque candidat actuel
                for candidat in candidats:
                    pgcd = gcd(distance, candidat)
                    if pgcd > 1:
                        temp.add(pgcd)
            
            # Si on trouve de nouveaux candidats valides, on met à jour la liste
            if temp:
                candidats = temp
        
        # 5. Convertir le set en liste triée
        resultat = sorted(list(candidats))
        
        return resultat if resultat else "?"
        
    except ValueError:
        return "?"


def lancer_kasiski() -> None:
    """Interface utilisateur pour l'analyse de Kasiski."""
    os.system('cls' if os.name == 'nt' else 'clear')
    
    try:
        texte = demander_entree("Analyse de Kasiski", "Entrez le texte chiffré à analyser")
        resultat = analyser_kasiski(texte)
        
        print(info("\nRésultat de l'analyse :"))
        if resultat == "?":
            print(info("Impossible de déterminer la taille de la clé."))
        else:
            print(succes(f"Tailles probables de la clé : {resultat}"))
            
    except (ValueError, FileNotFoundError) as e:
        print(erreur(f"\n{e}"))

    menuprincipale = input(prompt("\nAppuyez sur la touche entrée pour revenir au menu principal "))
    main.menu_principal()


if __name__ == "__main__":
    lancer_kasiski()

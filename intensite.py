#!/usr/bin/env python3
import re
import sys

# une ligne de mesure = deux nombres, le second peut être négatif
MOTIF = re.compile(r"^(\d+\.\d+)\s+(-?\d+\.\d+)\s*$")

def lire_spectre(chemin):
    donnees = []
    with open(chemin, encoding="utf-8", errors="replace") as fichier:
        for ligne in fichier:
            resultat = MOTIF.match(ligne)
            if resultat:              # on ignore l'en-tête
                longueur = float(resultat.group(1))
                intensite = float(resultat.group(2))
                donnees.append((longueur, intensite))
    return donnees

def indexer(donnees, pas=10):
    index = {}
    for longueur, intensite in donnees:
        cle = int(longueur // pas) * pas      # ex : 804.17 -> 800
        if cle not in index:
            index[cle] = []                   # nouvelle fenêtre
        index[cle].append((intensite, longueur))
    for cle in index:
        index[cle].sort()                     # tri par intensité
    return index

def afficher_stats(index, pas):
    for cle in sorted(index):
        valeurs = [intensite for intensite, longueur in index[cle]]
        nombre = len(valeurs)
        minimum = valeurs[0]                  # liste triée : le premier
        maximum = valeurs[-1]                 # et le dernier
        moyenne = sum(valeurs) / nombre
        print(f"[{cle} ; {cle + pas}[ nm : nombre={nombre}, "
              f"min={minimum}, moyenne={moyenne:.2f}, max={maximum}")

if __name__ == "__main__":
    fichier = sys.argv[1]
    pas = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    afficher_stats(indexer(lire_spectre(fichier), pas), pas)

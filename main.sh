#!/bin/bash

python3 intensite.py

def main():
if len(sys.argv)<2:
	print("usage:python3 intensite.py <fichier_spectre> [taille_fenetre] [fichier_index]") 
	sys.exit(1)
	spectrum_file=sys.argv[1]

if not os.path.isfile(spectrum_file):
	print(f"Erreur : fichier introuvable  -> {spectrum_file}")
	sys.exit(1)
	step=10.0

if len(sys.argv)>=3
	try:
	step =float(sys.argv[2]]
	if step <=0:
	 raise ValeurError
	except("Erreur: la taile de fenetre  

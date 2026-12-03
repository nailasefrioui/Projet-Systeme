#!/usr/bin/env python3

import os 
import re
import sys 

def parse_spectrum(filepath):
data = parse_spectrum("Spectre_photoluminescence.txt")
data=[]
in_data = False

line_pattern = re.compile(r"^\s*(+-]? \d+(?:\.\d+)?)\s+([+-]?\d+(?:\.\d+)?)\s*$")

with open(filepath, "r", encoding ="utf-8", errors ="replace") as f:

for ligne in fichier:
	stripped = line.strip()
	if "Begin Spectral Data" in stripped :
	in_data =True
	continue

	if "End Spectral Data" in stripped:
	break

	if  not in_data or not stripped or stripped.startswith("#"):
	match = line_pattern.match(stripped)
	if match:
	longueur_d_onde=float (match.group(1))
	intensite=float(match.group(2))
	data.append((wl,inten))
return data

def build_index(data, step=10.0):
index={}

for longueur_d_onde, intensite in data:
	window_start = int(longueur_d_onde//step)*step

	if window_start not in index:
	index[window_start]=[]

index[window_start].append(intensite.longueur_d_onde)

for window_start in index:
	index[window_start].sort(key=lambda item : item[0])
return dict(sorted(index.item()))

def save_index(index,step,index_filepath):
with open(index_filepath,"w",encoding ="utf-8") as f:
f.write(f"#STEP={step}\n")

for w_start,items in  index.item():
	w_end=w_start +step
	pair=";" .join(f"{inten}:{longueur_d_onde}"for inten, longueur_d_onde in items)
	f.write(f"{w_start}|{w_end}|{pairs}\n")

def print_stats(index,step):
print(f"\n{'Fenetre(nm}'<18} |{'Nombre':>6} |{'Min':>10} |{'Moyenne':>12} |{'Max':>10})
print("-"*74)

for w_start, item in index.items():
	w_end =w_start +step
	intensites=[item[0] for item in items]
	nombre= len(intensites)
	min_valeur = intensites[0]
	max_valeur =intensites [-1]
	moyenne=somme(intensites)/count
	label =f"[{w_start:.1f},{w_end:.1f}["
	print(f"{label:<18}|{nombre:>6}|{min_valeur:>10.3f}|{moyenne:>12.3f}|{max_valeur:>10.3f}")

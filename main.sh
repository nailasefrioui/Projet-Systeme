#!/bin/bash
# Usage : ./main.sh fichier_spectre [pas]

if [ $# -lt 1 ]; then
    echo "Usage : $0 fichier_spectre [pas]"
    exit 1
fi

fichier="$1"
pas="${2:-10}"    # 10 par défaut

if [ ! -f "$fichier" ]; then
    echo "Erreur : fichier '$fichier' introuvable"
    exit 1
fi

python3 intensite.py "$fichier" "$pas"

#!/bin/bash
if [ ! -f intensite.py ] || [ ! -f recherche_plot.py ]; then
    echo "Erreur : intensite.py ou recherche_plot.py est introuvable. Veuillez mettre les scripts dans le dossier courant"
    exit 1
fi

if [ ! -r "$1" ]; then
    echo "Erreur : Vous n'avez pas les droits de lecture sur '$1' "
    exit 1
fi

if [ $# -lt 1 ] || [ $# -gt 2 ]; then
    echo "Veuillez entrez seulement le fichier.txt et le pas en argument"
    exit 1
fi

if [[ "$1" != *.txt ]]; then
    echo "Erreur : le fichier doit être au format .txt."
    exit 1
fi

if [ ! -f "$1" ]; then
    echo "Erreur : le fichier '$1' est introuvable."
    exit 1
fi

if [ $# -eq 2 ]; then
    if ! [[ "$2" =~ ^-?[0-9]+$ ]]; then
        echo "Erreur : le pas ne doit contenir ni lettres ni caractères spéciaux."
        exit 1
    fi

    if [ "$2" -le 0 ]; then
        echo "Erreur : le pas doit être un entier strictement positif."
        exit 1
    fi
fi

python3 intensite.py "$@"

if [ $# -lt 1 ] || [ $# -gt 2 ]; then
    echo "Veuillez entrez seulement le fichier.txt et le pas en argument"
    exit 1
fi

if [ $# -eq 2 ]; then
    if ! [[ "$2" =~ ^[0-9]+$ ]] || [ "$2" -eq 0 ]; then
        echo "Erreur : le pas doit être un entier strictement positif."
        exit 1
    fi
fi

python3 recherche_plot.py $@

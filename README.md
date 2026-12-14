Ce programme sert à extraire les données d'un fichier à deux colonnes séparées par une tabulation et contenant un spectre (longueurs d'onde et intensités). Les lignes vides, les commentaires et les lignes non numériques sont ignorés.
Il range les données dans des fenêtres de longueurs d'onde avec un pas par défaut de 10, modifiable en argument. Il trace le spectre
sur toute la plage de données et permet de zoomer de manière interactive sur la fenêtre souhaitée, grâce à des cases situées sous le
graphique. Il calcule aussi, pour chaque fenêtre, le nombre d'intensités, le maximum, le minimum et la moyenne.
Pour utiliser le zoom taper un min et un max dans les cases, appuyer sur Entrée, et recommencer autant de fois que voulu. Vous
pouvez revenir à la courbe initiale en appuyant sur le bouton reset.

Prérequis
- Linux ou WSL (Windows Subsystem for Linux)
- Python 3
- matplotlib

Fichiers
- main.sh : vérifie les arguments et lance le programme
- intensite.py : lecture du fichier, calculs, statistiques et tracé du spectre
- recherche_plot.py : zoom avec deux champs Min / Max

Pour lancer main.sh, assurez-vous que les deux scripts Python (intensite.py et recherche_plot.py) sont dans le même dossier
que main.sh, ainsi que le fichier .txt (sauf si vous indiquez son chemin) dont vous extrairez les données.

Pour exécuter main.sh depuis votre terminal, tapez :

./main.sh fichier.txt [pas]                    # Le pas doit être un nombre entier strictement positif.

exemple : ./main.sh Spectre_photoluminescence.txt 30

ou : bash main.sh fichier.txt [pas]

exemple : bash main.sh Spectre_photoluminescence.txt 30

Si le fichier .txt n'est pas dans le dossier courant, vous devez indiquer son chemin (exemple) :

./main.sh "/mnt/c/Users/Name/Downloads/fichier.txt" 10

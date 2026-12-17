
====================== ANALYSE DE SPECTRE DE PHOTOLUMINESCENCE : ==================================

Ce projet permet d'extraire les mesures d'un spectre de photoluminescence (longueurs d'onde en nm et intensités) depuis un fichier texte à deux colonnes séparées par une tabulation, 
de les indexer par fenêtres de longueurs d'onde, de calculer des statistiques descriptives par fenêtre et d'explorer visuellement le spectre de manière interactive.

Les lignes vides, les lignes de commentaire et les lignes non numériques sont ignorées lors de la lecture. Les données sont regroupées dans des fenêtres de largeur fixe (pas par défaut : `10` nm, modifiable en argument), avec pour chaque fenêtre :
- le nombre de mesures d'intensité,
- la valeur minimale,
- la valeur maximale,
- la valeur moyenne.

Le tracé affiche le spectre sur la plage de données et permet de cibler un intervalle de longueurs d'onde (`Min` et `Max`) de manière interactive : renseignez les bornes souhaitées, validez avec **Entrée**, 
ou cliquez sur **Reset** pour revenir à l'affichage initial.

---

================================  PRÉREQUIS :  ======================================

- **Linux** ou **WSL** (Windows Subsystem for Linux)
- **Python 3**
- **matplotlib** *(uniquement `os`, `re`, `sys` et `matplotlib` sont utilisés dans le projet)*

---

=============================== STRUCTURE DU PROJET : ======================================

- `main.sh`           : Vérifie les arguments et lance le programme.
- `intensite.py`      : Lecture du fichier, calculs, statistiques et tracé du spectre.
- `recherche_plot.py` : filtre/affiche les intensités sur l'intervalle de longueurs d'onde demandé et met à jour le graphique via les champs `Min` / `Max` et le bouton `Reset`.

Placez `main.sh`, `intensite.py` et `recherche_plot.py` dans un même répertoire. Le fichier `.txt` peut se trouver dans le même dossier ou ailleurs si vous précisez son chemin.

---

=============================== UTILISATION : ============================================


Si nécessaire, rendez le script principal exécutable :

===> Bash ;
  
  chmod +x main.sh

---> Depuis votre terminal :

./main.sh fichier.txt [pas]                            # le pas doit être un nombre entier strictement positif

ou :

bash main.sh fichier.txt [pas]

--- 

====================================== EXEMPLE DE LANCEMENT : =========================================


./main.sh Spectre_photoluminescence.txt 30         # appelle le fichier "Spectre_photoluminescence.txt" et applique un pas de 30

* Si le fichier .txt n'est pas dans le dossier courant, vous devez indiquer son chemin (exemple) :

	./main.sh "/mnt/c/Users/Name/Downloads/fichier.txt" 10

#!/usr/bin/env python3
import os, re, sys
import matplotlib.pyplot as plt
from recherche_plot import zoom

########################### Extraction des données ##############################################

longueurs_onde = [] #colonne 1
intensites = [] #colonne 2

fichier = open(sys.argv[1])

for ligne in fichier :
    ligne = ligne.strip() #supprime les espaces/tab en début et fin de ligne
    if ligne.startswith(("#","@","&","$","%")):
        continue
    colonnes = ligne.split()
    if len(colonnes) < 2 :
        continue
    try:
        nm = float(colonnes[0])
        inten = float(colonnes[1])
    except ValueError:
            print(f"Ligne ignorée (non numérique) : {ligne}")
            continue
    
    longueurs_onde.append(float(colonnes[0]))
    intensites.append(float(colonnes[1]))

if not longueurs_onde:
        sys.exit("Erreur : aucune donnée numérique exploitable dans le fichier.")
########################### Création du dictionnaire ###########################################

if len(sys.argv) > 2:
    pas = int(sys.argv[2])
else:
    pas = 10

min_f = (min(longueurs_onde)//pas)*pas
max_f = min_f + pas

dictionnaire = {}

while min_f <= max(longueurs_onde) :
    liste_int = []
    liste_nm = [] 
    for i in range(len(longueurs_onde)) :
        if max_f > longueurs_onde[i] >= min_f :
            liste_int.append(intensites[i])
            liste_nm.append(longueurs_onde[i])
    dictionnaire[min_f] = {"intensité": liste_int, "nm": liste_nm} 
    
    min_f = max_f
    max_f = min_f + pas

########################################### Affichage des données #########################################################

for min_f in dictionnaire :
    valeurs = dictionnaire[min_f]["intensité"]
    if len(valeurs) > 0 :
        v_num = len(valeurs)
        v_min = min(valeurs)
        v_max = max(valeurs)
        v_moy = sum(valeurs)/len(valeurs)

        print('la fenetre : ', min_f , "contient ", v_num, 'intensités. ' ,'La valeur minimum est', v_min, 'La valeur maximum est', v_max, "L'intensite moyenne est ", v_moy)

    else :
        print('Aucune intensité enregistré dans cette fenetre')

########################### Tracé du spectre complet ###########################################

fig, ax = plt.subplots(figsize=(10, 6))
plt.subplots_adjust(bottom=0.25)

ax.plot(longueurs_onde, intensites)
ax.set_xlabel("Longueur d'onde (nm)")
ax.set_ylabel("Intensité")
ax.set_title("Intensité en fonction de la longueur d'onde")
ax.grid(True)

########################### Zoom (recherche_plot) ##############################################

graphique = zoom(fig, ax, dictionnaire, pas, min(longueurs_onde), max(longueurs_onde))

plt.show()
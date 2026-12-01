import os, re, sys, matplotlib
from intensite import dictionnaire, pas


x = float(input("Veuillez entrer une longueur d'onde minimal"))
y = float(input("Veuillez entrer une longueur d'onde minimal"))

if x >= y :
    print("erreur la borne min doit être inférieur à la borne max")
    sys.exit(1)

debut = (x//pas)*pas
fin = (y//pas)*pas

nm_demandes = []
int_demandes = []

for cle in range(debut, fin + pas , pas):
    if cle in dictionnaire:
        liste_nm = dictionnaire[cle]["nm"]
        liste_int = dictionnaire[cle]["intensités"]

        for i in range(len(liste_nm)):
            if x <= liste_nm[i] <= y:
                nm_demandes.append(liste_nm[i])
                int_demandes.append(liste_nm)

if len(nm_demandes) == 0 :
    print("Aucune données dans la plage de valeurs demandées")


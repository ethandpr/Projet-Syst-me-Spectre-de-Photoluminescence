import matplotlib.pyplot as plt
from matplotlib.widgets import TextBox, Button

def zoom(fig, ax, dictionnaire, pas, nm_min_fichier, nm_max_fichier):
    
    def extraire(x, y):
        # Extraction des données depuis le dictionnaire selon les fenêtres choisies
        debut = int((x // pas) * pas)
        fin = int((y // pas) * pas)

        nm_demandes = []
        int_demandes = []

        for cle in range(debut, fin + pas, pas):
            if cle in dictionnaire:
                liste_nm = dictionnaire[cle]["nm"]
                liste_int = dictionnaire[cle]["intensité"]

                for i in range(len(liste_nm)):
                    if x <= liste_nm[i] <= y:
                        nm_demandes.append(liste_nm[i])
                        int_demandes.append(liste_int[i])

        return nm_demandes, int_demandes

###################################### Définition des valeurs possibles à saisir ############################

    def appliquer(_=None):
        try:
            x = float(box_min.text.replace(",", "."))           # Remplace les virgules par des points
            y = float(box_max.text.replace(",", "."))
        except ValueError:
            ax.set_title("Erreur : entrez deux nombres")
            fig.canvas.draw_idle()                               # Rafraîchit la fenêtre d'affichage
            return

        if x >= y:                                               # Cas où le min est supérieur ou égal au max
            ax.set_title("Erreur : min doit être inférieur à max")
            fig.canvas.draw_idle()
            return

        nm_demandes, int_demandes = extraire(x, y)
        if not nm_demandes:                                      # Cas où la plage de données n'existe pas
            ax.set_title("Aucune donnée dans cette plage")
            fig.canvas.draw_idle()
            return

####################################### Paramètres d'affichage de la courbe #######################################

        marge = 0.05 * (max(int_demandes) - min(int_demandes) or 1)        # Marge de 5 % de la hauteur de la courbe
        ax.set_xlim(x, y)
        ax.set_ylim(min(int_demandes) - marge, max(int_demandes) + marge)  # Affiche en ordonnée jusqu'au max de la courbe + marge
        ax.set_title(f"Zoom : {x} à {y} nm")
        fig.canvas.draw_idle()

################################ Bouton réinitialisation #########################################

    def reinitialiser(_):                                        # Pour revenir au graphe d'origine
        box_min.set_val(f"{nm_min_fichier}")
        box_max.set_val(f"{nm_max_fichier}")
        appliquer()

###################################### Création des cases interactives ##############################################

    ax_min = fig.add_axes([0.30, 0.08, 0.1, 0.06])               # Taille et position des cases interactives
    ax_max = fig.add_axes([0.65, 0.08, 0.1, 0.06])

    box_min = TextBox(ax_min, "Min (nm) ", initial=f"{nm_min_fichier}")
    box_max = TextBox(ax_max, "Max (nm) ", initial=f"{nm_max_fichier}")

    ax_reset = fig.add_axes([0.82, 0.08, 0.1, 0.06])             # Bouton reset
    bouton_reset = Button(ax_reset, "Reset")
    bouton_reset.on_clicked(reinitialiser)

    box_min.on_submit(appliquer)                                 # Appelle appliquer quand on appuie sur Entrée
    box_max.on_submit(appliquer)

    return box_min, box_max, bouton_reset
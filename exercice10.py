# on importe  matplotlib as plt 
import matplotlib.pyplot as plt
# on importe  pandas aussi 
import pandas as pd
#  on charge le fichier csv 
df=pd.read_csv("revisions.csv")
# on crée un  noubeau figure 
# graphique 1
plt.figure()
# on  crée  un  histogramme
plt.hist(df["note"], bins=5, edgecolor="black")
# on l'enregestre dans un fichier 
plt.savefig("histogramme.png")
# on l'affiche 
plt.show()
# Les notes sont réparties uniformément entre 8 et 17 :
# chaque intervalle contient exactement 2 élèves.
# Trace un nuage de points : les heures en abscisse, les notes en ordonnée.
# graphique 2
plt.figure()
plt.scatter(df["heures"],df["note"])
plt.title("l'évolution des notes  en fonction des heures ")
plt.xlabel("heures")
plt.ylabel("note")
# on l'enregistre  dans un  fichier
plt.savefig("nuages.png") 
# on ferme  prés avoir enregestré 
# Plus les heures de révision augmentent, plus la note est élevée.
# Les points sont presque alignés : la relation est proche d'une droite.
plt.close()


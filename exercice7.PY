#  pandas 
import pandas as pd
# lire  un fichier csv
df = pd.read_csv("note.csv")
# Sélection : affiche seulement la colonne nom.
print("les noms ")
print(df["nom"])
#Filtre : affiche les élèves qui ont au moins 10
print("les élèves qui ont au moins 10")
print(df[df["note"]>=10])
# Tri : affiche tous les élèves, de la meilleure note à la moins bonne.
print("tous les élèves, de la meilleure note à la moins bonne.")
print(df.sort_values("note",ascending=False))

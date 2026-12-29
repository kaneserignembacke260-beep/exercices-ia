# l'exercice 9
import pandas as pd 
df=pd.read_csv("notes_manquantes.csv")
# Charger le fichier et affiche le nombre de valeurs manquantes par colonne.
print(df.isna().sum())
# on affiche le tableau initial 
print("le tableau initial")
print(df)
# Supprime la ligne où le nom manque.
print("on supprime les lignes ou le nom et voici le resultat ")
df=df.dropna(subset=["nom"])
# on affiche les noms
print(df)
# Remplace les notes manquantes par la moyenne ou la médiane.
print("on remplace  les valeurs  manquantes de note  par la moyenne  ")
df["note"]=df["note"].fillna(df["note"].mean())
print(df)
# Remplace la matière manquante par "Inconnue".
print("on remplace les matiéres manquantes par inconnu ")
df["matiere"]=df["matiere"].fillna("inconnue")
print(df)
# Vérifie qu'il ne reste aucune valeur manquante.
print(df.isna().sum().sum())
# pour  voir  si toutes les modifications  sont prise en compte 
print("voici le tableau  bien nettoyé ")
print(df)
# Moyenne choisie car les notes n'ont pas de valeur extrême ;
# sinon j'aurais pris la médiane, moins sensible à ces valeurs.
print(df["note"].median())
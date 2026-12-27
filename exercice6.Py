#  pandas 
import pandas as pd
# lire  un fichier csv
df = pd.read_csv("note.csv")
# on affiche les 5 premiers  lignes 
print(df.head())
# on  cherche les informations  
df.info()
print(df.shape)
# 1. Sujet des données :
# 2. Nombre de lignes :
# 3. Nombre de colonnes et leurs noms :
# 4. Type de chaque colonne :
# 5. Valeurs manquantes :
print(df.isna().sum())        # nombre de valeurs manquantes par colonne
print(df.isna().sum().sum())  # total dans tout le tableau
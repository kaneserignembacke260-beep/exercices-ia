# l'exercice 8
import pandas as pd 
df=pd.read_csv("classes.csv")
# La note moyenne par groupe.
print(df.groupby("groupe")["note"].mean())
# La note moyenne par matière
print(df.groupby("matiere")["note"].mean())
# Pour chaque groupe : le nombre d'élèves, la note minimale, maximale et moyenne, dans un
# seul tableau 
print(df.groupby("groupe")["note"].agg(["count","min","max","mean"]))
# La moyenne par groupe et par matière en même temps.
print(df.groupby(["groupe","matiere"])["note"].mean())
# trie les moyennes par matière, de la plus haute à la plus basse.
print(df.groupby("matiere")["note"].mean().sort_values(ascending=False))


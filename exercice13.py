# Exercice 11 : séparer les données d'entraînement et de test
# Exercices 12 et 13 : régression linéaire et évaluation du modèle
# Jeu de données : California Housing ("logements de Californie")
# La Californie est un État des États-Unis.
# Chaque ligne décrit un quartier (données du recensement de 1990) :
# revenu médian, âge des maisons, nombre moyen de pièces, etc.
# Le but, plus tard, sera de prédire le prix médian des maisons du quartier.
#
# Objectif d'aujourd'hui : séparer les données en deux parties
#   - 80 % pour l'entraînement (le modèle apprend)
#   - 20 % pour le test (on vérifie sur des données jamais vues)

# On importe la fonction qui charge le jeu de données (fetch = aller chercher)
from sklearn.datasets import fetch_california_housing
# On importe la fonction qui sépare les données
from sklearn.model_selection import train_test_split
# on importe  la fonction qui permet de faire la regression 
from sklearn.linear_model import LinearRegression
# 
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score
# Chargement des données sous forme de tableaux Pandas
data = fetch_california_housing(as_frame=True)

X = data.data    # les 8 colonnes qui servent à deviner
y = data.target  # la colonne à deviner : le prix (MedHouseVal)

print("X :", X.shape)
print("y :", y.shape)

# Séparation : 80 % entraînement, 20 % test
# random_state permet d'obtenir la même séparation à chaque lancement
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("X_train :", X_train.shape)
print("X_test :", X_test.shape)
print("y_train :", y_train.shape)
print("y_test :", y_test.shape)
print(X_train.head())

# Pourquoi ne pas évaluer le modèle sur les données d'entraînement ?
# Parce qu'il les a déjà vues : il pourrait les avoir apprises par cœur.
# Le score serait trop optimiste. Les données de test montrent
# s'il sait prédire sur des cas nouveaux.



# exercice12
# on  initialise le modéle 
model=LinearRegression()
# L'entraîner avec fit
model.fit(X_train,y_train)
# Prédire avec predict, et ranger le résultat dans y_pred
y_pred=model.predict(X_test)
# Afficher les 5 premières prédictions et les 5 premiers vrais prix (y_test)
print("faisons le test du modéle ")
print("valeurs prédites:",y_pred[:5])
print("les vraies valeurs",y_test.head())
# On importe les fonctions qui mesurent les erreurs du modèle
mae = mean_absolute_error(y_test, y_pred)
print("mae",mae)
# la racine de la moyenne des erreur2
rmse=root_mean_squared_error(y_test, y_pred)
print("rmse",rmse)
# 1 − (somme des erreurs²) / (somme des écarts² à la moyenne)
r2=r2_score(y_test, y_pred)
print("r2",r2)
# Comparaison (exercice 12) : les prédictions ne sont pas égales aux vrais prix.
# Exemple : prédit 71 912 $, vrai prix 47 700 $.

# MAE = 0,533 : en moyenne, le modèle se trompe d'environ 53 300 $.

# RMSE = 0,746 : racine de la moyenne des erreurs au carré (environ 74 600 $).
# Il dépasse le MAE car les grosses erreurs pèsent plus.

# R2 = 0,576 : le modèle explique environ 58 % des variations de prix.
# Il fait mieux que de toujours répondre le prix moyen,
# mais il reste loin de 1 : on peut essayer d'autres modèles.



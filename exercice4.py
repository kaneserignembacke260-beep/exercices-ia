#   fonctions  python 
l=[2,1,3,20,12,10,19,20,14]
def calcul_maximum(li:list)->int:
    return max(li)  
def calcul_moyenne(li:list) -> float:
    return sum(li)/len(li)


# on  vérifie  les calculs 
c=calcul_maximum(l)
print(f"voici le maximun {c}")
moyenne=calcul_moyenne(l)
print(f"voici la moyenne {moyenne:.2f}")
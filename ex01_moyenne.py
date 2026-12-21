prenom="SERIGNE"
note1=15
note2=13
note3=13.5
note4=20
note5=18.25
# on  calcule la somme
total =note1+note2+note3+note4+note5
# on calcule la moyenne
moyenne=total/5
# on affiche les variables 
print(f"{prenom} a une moyenne de {moyenne:.2f}")
# affichage des types 
print("le type de note 1",type(note1))
print("type de prénom",type(prenom))
print("type de moyenne",type(moyenne))
print("type de total ",type(total))
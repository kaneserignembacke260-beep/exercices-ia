notes={"serigne":17,"AWA":15,"soda":13,"tapha":16,"diarra":13}
#Ajoute un élève après la création, puis modifie la note d'un autre.
notes["fatou"]=10
notes["AWA"]=14.5
# on affiche  le nouveau  notes 
for nom, note in  notes.items():
    print(nom,note)
# on cherche  le meilleur éléves  en utilisant  une bouclee
max=0
for nom, note in  notes.items():
    if note  >max :
        max=note
        res=nom
print(f"le meilleur éleve est :{res} avec une  note  de {max}/20");

# on affiche la moyenne
valuenotes=notes.values()
moyenne=sum(valuenotes)/len(valuenotes)
print("voici la moyenne de la classe {moyenne} ")
# on cherche   ici les  éléves qui sont une  notes inférieur  à la moyenne
print("ceux qui sont  dessus  de la moyenne")
for nom, note in notes.items():
    if note > moyenne:
        print(nom)


    


    

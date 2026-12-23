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


    

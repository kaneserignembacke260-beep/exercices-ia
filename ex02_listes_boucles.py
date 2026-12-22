#les boucles  rappels 
notes=[15, 8, 13.5, 20, 9.5, 18.25, 11, 6]
#affiche chaque note avec une f-string,
total=0
for note in notes :
    print(f"note : {note}")
#calcule la somme avec une variable total
    total+=note
    print(f"total : {total}")
moyenne=total/len(notes)
print(f"moyenne :{moyenne:.2f}")
#affiche les notes strictement superieur à 10
compteur=0
for note in notes :
    if note > 10:
        print(f"note superieur à 10 :{note}")
        compteur+=1
print(f"{compteur} notes sur {len(notes)} sont superieur à  10 ")

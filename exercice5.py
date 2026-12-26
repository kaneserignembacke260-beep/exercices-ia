# lire  un fichier csv 
import csv
# on lit  le fichier   d'abord 
def result(note:int)-> str:
    if note >=10:
        return  "admis(e)"
    else:
        return "ajourné(e)"
#
with open("note.csv", "r", newline="", encoding="utf-8") as f :
    lignes = list(csv.DictReader(f))
    for ligne in lignes :
        ligne["resultat"]=result(int(ligne["note"]))
with open("resultat.csv","w",newline='',encoding="utf-8") as f:
    writers=csv.DictWriter(f,fieldnames=["nom","note","resultat"])
    writers.writeheader()
    writers.writerows(lignes)
     
    
    
      

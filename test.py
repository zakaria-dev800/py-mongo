
from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017/")

db = client["gestion_etudiants"]
collection = db["etudiants"]


def ajouter():
    print("\n Ajouter un étudiant")
    nom = input("Nom : ")
    age = int(input("Age : "))
    filiere = input("Filière : ")

    dernier_etudiant = collection.find({"id": {"$exists": True}}).sort("id", -1).limit(1)
    dernier_etudiant = list(dernier_etudiant)  

    if dernier_etudiant:
        new_id = dernier_etudiant[0]["id"] + 1
    else:
        new_id = 1

    collection.insert_one({
        "id": new_id,
        "nom": nom,
        "age": age,
        "filiere": filiere
    })
    print(f" Étudiant ajouté avec ID {new_id}")

def afficher():
    print("\n Liste des étudiants")

    etudiants = list(collection.find({"id": {"$exists": True}}).sort("id", 1))

    if not etudiants:
        print(" Aucun étudiant trouvé.")
        return

    for e in etudiants:
        id_etu = e.get("id", "N/A")
        nom = e.get("nom", "N/A")
        age = e.get("age", "N/A")
        filiere = e.get("filiere", "N/A")
        print(f"ID: {id_etu} | {nom} | {age} | {filiere}")

def modifier():
    afficher()
    try:
        id_etu = int(input("\nID de l'étudiant à modifier : "))
    except ValueError:
        print(" Veuillez entrer un nombre valide")
        return


    nouveau_nom = input("Nouveau nom : ")
    nouvel_age = int(input("Nouvel age : "))
    nouvelle_filiere = input("Nouvelle filière : ")
    
    result = collection.update_one(
        {"id": id_etu}, 
        {"$set": {
            "nom": nouveau_nom,
            "age": nouvel_age,
            "filiere": nouvelle_filiere
        }}
    )

    if result.modified_count:
        print(" Étudiant modifié avec succès")
    else:
        print(" ID non trouvé")


def supprimer():
    afficher()
    try:
        id_etu = int(input("\nID de l'étudiant à supprimer : "))
    except ValueError:
        print("veuillez entrer un nombre valide")
        return

    result = collection.delete_one({"id": id_etu}) 
    if result.deleted_count:
        print(" Étudiant supprimé avec succès")
    else:
        print(" id non trouve")

def menu():
    while True:
        print("""
======== MENU ========
1. Ajouter
2. Afficher
3. Modifier
4. Supprimer
5. Quitter
======================
        """)

        choix = input("votre choix : ")

        if choix == "1":
            ajouter()
        elif choix == "2":
            afficher()
        elif choix == "3":
            modifier()
        elif choix == "4":
            supprimer()
        elif choix == "5":
            print("au revoir")
            break

if __name__ == "__main__":
    menu()

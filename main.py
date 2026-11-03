#mongodb://localhost:27017/ lien de connection vers mongodb
#client = MongoClient("mongodb://localhost:27017/")
#db = client["Projet_mongodb"]
#collection_character = db["character"]

#(lancement du jeux)
#demander au joueur si il veut jouer (1 jouer, 2 quitter)
#si le input est valide  
    #si joueur choisis 1
        #demander un pseudo
        #envoyer le pseudo dans mongodb
        #lancer le jeux
    #si joueur choisis 2
        #quitter
#voir si le input du joueur est valide
    #afficher (la valeur entrer est mauvaise)
    #sinon redemander le choix

#(création de l'equipe)

#tant que le nombre de personnage dans l'equipe est en dessous de 3
    #afficher les personnage au joueur (classe, pv, degat)
    #demander un personnage au joueur
    #verifier si le choix est valide
    #verifier si le choix est invalide
    #si le choix est valide 
        #creer une copie du personnage
        #enregistrer la copie du personnage choisis dans une liste equipe
        #enleve ce choix dans les personnage selectionnable 
    #si le choix est invalide
        #afficher ("choix invalide veuillez choisir de nouveau")
        #recommancer le choix du personnage invalide
#afficher l'equipe choisie
#commencer le jeux   

#(combat)
#recuperation de l'equipe character dans mongodb
#recuperation de l'equipe monstre dans mongodb
#boucle qui relance le combat tant que une equipe est en vie & monstre en vie
    #si monstre est invalide  
        #tirage d'un monstre aléatoirement
        #
    #(choix de l'ordre d'attaque fixe)
    #si un joueur/monstre attaque monstre/joueur
        #pv -= dgt
    #(A utiliser plus tard lors de l'enregistrement de la partie : envoyer l'information a mongodb)
    #affiche les pv restant et les dgt ocasionner


#si l'equipe character perd
    #afficher defaite
#si l'equipe monstre perd
    #afficher victoire
#les joueur attaque puis les monstres

def main ():
    db = connected_db()
    while True:

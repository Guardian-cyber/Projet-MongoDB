#import pymongo
#from pymongo import MongoClient


#Premier etape
#(recuperation_du_choix_valide)
#(choix_du_lancement_du_jeux)

    #(boucle_de_recuperation_du_choix_valide)
    #tant que choix est invalide

        #(recuperation_du_choix_)(min, max)
        #afficher les choix_de_lancement
        #demander un choix_de_lancemment valide (1 ou 2)
        #recuperation du choix_de_lancement valide

    #(choix_du_lancement_du_jeux)
    #si choix_de_lancement = 1
        #demander un pseudo
        #recuperer un pseudo
        #lancer_le_jeux()
    #si choix_de_lancement = 2
        #quitter (fin du programme)

#Deuxieme etape 
#(Choix des personnage)
#(Verification du choix des personnages)
#(creation de l'equipe)

    #lancement du jeux
    #def lancer_le_jeux()

    #(creation de l'equipe vide)
    #Creation d'une equipe vide

    #(boucle_de_recuperation_de_personnage)
    #tant que taille equipe len(equipe) !=3

        #(recuperation du choix_de_personnage valide)
        #afficher les personnages_selectionnable
        #demander un choix_de_personnage valide
        #recuperer un choix_de_personnage valide

        #(verifier si le choix_du_personnage est dans personnages_selectionable)
        #creer une copie du personnages_selectionnable
        #enregistrer la copie du personnages_selectionnable choisis dans equipe
        #enleve ce choix dans les personnage selectionnable 
        #(recuperation du choix_de_personnage valide)


#Troisieme etape
#(mise ne place de l'equipe et du monstre)
#(combat equipe contre le monstre)
#(Augmentation du score  & Fin du combat?)
#import random
#import pymongo
#from pymongo import Projet_mongodb

    #(creation de l'equipe monstre)
    #Creation de equipe_monstre (list)

    #(importer les monstres de la collection dans l'equipe)
    #db[monstre] = monstre_collection
    #prendre un monstre  aléatoire dans monstre_collection
    #enregistrer le monstre de monstre_collection choisis aléatoirement dans equipe_monstre

    #(fonctionnement du combat)
    #tant que un membre de equipe est en vie
        #si equipe_monstre est mort (pv <= 0)
        #

    #si monstre_est_mort
        #recuperer un monstre aléatoirement parmi monstre_collection
        #ajout du monstre dans l'equipe_monstre

    #tant que equipe est en vie

#etape numero quatre
#(compteur de vague)
#(calcul des dgt)
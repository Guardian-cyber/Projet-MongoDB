#mongodb://localhost:27017/ lien de connection vers mongodb
#client = MongoClient("mongodb://localhost:27017/")
#db = client["Projet_mongodb"]
#collection_character = db["character"]

#Premier etape
#(recuperation_du_choix_valide)
#(choix_du_lancement_du_jeux)

    #(boucle_de_recuperation_du_choix_valide)
    #tant que choix est invalide ####

        #(recuperation_du_choix_)(min, max)
        #afficher les choix_de_lancement
        #demander un choix_de_lancemment valide
        #recuperation du choix_de_lancement valide

    #(verification du choix_valide)
    #si choix_de_lancement est un choix_valide
        #recuperer choix_de_lancement

    #(choix_du_lancement_du_jeux)
    #si choix = 1
        #demander un pseudo
        #recuperer un pseudo
        #lancer le jeux
    #choix = 2
        #quitter

#Deuxieme etape
#(Choix des personnage)
#(Verification du choix des personnages)
#(creation de l'equipe)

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

    #tant que equipe est en vie & monstre en vie
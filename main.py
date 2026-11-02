#mongodb://localhost:27017/

#(lancement du jeux)
#demander au joueur si il veut jouer (1 jouer, 2 quitter)
#si joueur choisis 1
    #lancer
#si joueur choisis 2
    #quitter
#voir si le input du joueur est valide
#si le input est valide  
    #demander un pseudo
    #envoyer le pseudo dans mongodb
    #lancer le jeux
#si le input est invalide  
    #sinon redemander le choix

#(création de l'equipe)

#verifier que le nombre de personnage dans l'equipe est valide
#tant que le nombre de personnage dans l'equipe est invalide 
    #afficher les personnage au joueur
    #demander un personnage au joueur
    #on ajoute le personnage choisis dans l'equipe
    #utiliser une boucle (pour choisir 3 personnage)
        #choix de personnage (x3)
        #envoyer l'info dans mongodb 
    #verifier si le nombre de peronnage choisis = nombre de personnage a avoir
    #verifier si le choix est invalide
        #Supprimer les personnage selectionner dans la base de donné
        #recommancer le choix
    #verifier si le nombre de personnage est valide
        #commencer le jeux   

#(combat)
#recuperation de l'equipe character dans mongodb
#recuperation de l'equipe monstre dans mongodb
#(choix de l'ordre d'attaque fixe)
#si un joueur attaque monstre
    #calcule des dgt
    #envoyer l'information a mongodb
    #affiche les pv restant et les dgt ocasionner
#boucle qui relance les attaques tant que une des 2 equipe est mort
#si l'equipe character perd
    #afficher defaite
#si l'equipe monstre perd
    #afficher victoire
#les joueur attaque puis les monstres


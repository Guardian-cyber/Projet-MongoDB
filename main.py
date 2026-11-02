#mongodb://localhost:27017/

#(lancement du jeux)
#demander au joueur si il veut jouer (1 jouer, 2 quitter)
#si joueur choisis 1
    #lancer
#si joueur choisis 2
    #quitter
#voir si le input du joueur est valide
    #lancer le jeux si le input est valide

    #arreter le jeux si le input est invalide

#(création de l'equipe)
#afficher les personnage au joueur
#demander un personnage au joueur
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
#choix de l'ordre d'attaque fixe
#boucle qui relance les attaques tant que une des 2 equipe est mort
#si l'equipe character perd
    #afficher defaite
#si l'equipe monstre perd
    #afficher victoire
#les joueur attaque puis les monstres
#calcule des dgt reçu
#envoyer l'information a mongodb
#afficher les pv restant et les dgt ocasionner
#

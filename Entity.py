#Fichier CLASS Entite
class Entity:
    def __init__(self, hp: int, attack: int, defense: int):

        self.hp = hp 
        self.hpmax = hpmax
        self.attack = attack
        self.defense = defense

    def is_alive(self):
        #si l'entite a des pv > 0
        if self.hp > 0:
            print("test retour des pv")
        #on retourne que entiter est en vie
            return True
        return False


    def Take_Damage(self, degats):

        


    def Heal(self, soin):

        self.hp = self.hp + soin
        return self.hp

        if self.hp > self.hpmax:
            return self.hp == self.hpmax

    def attack(self, target):
        degats = self.attack - self.defensex
        self.hp = self.hp - degats
        print("test calcul des dgt")
        return self.hp



    def PlayTurn(self):

        #enemy attak joueur aleatoire
        #joueur choisis parmi les enemy

        




#fichier class Enemy
class Monster:
    def __init__(self, hp: int, attack: int, defense: int, dropable: int):

        self.hp = hp 
        self.hpmax = hpmax
        self.attack = attack
        self.dropable = dropable

    def drop_loot(self):
        
        self.dropable = []
        #self.dropable = [Item]

        return 

#fichier class charactee
class Character:

    def __init__(self, hp: int, attack: int, defense: int):


        self.hp = hp 
        self.hpmax = hpmax
        self.attack = attack
        self.defense = defense



#class enemy



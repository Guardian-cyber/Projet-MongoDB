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

        self.hp = self.hp - degats
        print("test calcul des pv perdu")
        return self.hp        


    def Heal(self, soin):

        self.hp = self.hp + soin
        return self.hp

        if self.hp > self.hpmax:
            return self.hp == self.hpmax

    def attack(self, target):
        degats = target.attack - self.defensex
        self.hp = self.hp - degats
        print("test calcul des dgt")
        return degats



    def PlayTurn(self):

        print("rien")
        #enemy attak joueur aleatoire
        #joueur choisis parmi les enemy

if __name__ == "__main__":

    Guerrier = Entity(name="Guerrier", hp=100, defense=10, attack=15)
    Mage = Entity(name="Mage", hp=80, defense=5, attack=20)
    print(name="Guerrier")
    

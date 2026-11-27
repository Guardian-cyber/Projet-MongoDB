#from classItem import EnemyListDict   # on importe les Item 
#Fichier CLASS Entite
class Entity:
    def __init__(self, name: str, hp: int, attack: int, defense: int):
        
        self.name = name
        self.hp = hp 
        self.hpmax = hp
        self.attack = attack
        self.defense = defense

    def is_alive(self):
        #si l'entite a des pv > 0
        if self.hp > 0:
        #on retourne que entiter est en vie
            return True
        self.hp = 0
        return self.hp, False


    def Take_Damage(self, degats):

        self.hp = self.hp - degats
        return self.hp        

    def Heal(self, soin):

        if self.hp > self.hpmax:
            return self.hp == self.hpmax

        self.hp = self.hp + soin
        return self.hp


    def attack_target(self, target):
        degats = target.attack - self.defense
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
    Goblin = Entity(name="Goblin", hp=50, defense=5, attack=10)
    print(Guerrier.hp)
    
    print(Guerrier.hp, Guerrier.hpmax)
    Guerrier.Take_Damage(30)
    print(Guerrier.hp, Guerrier.hpmax)

    Guerrier.Take_Damage(Goblin.attack)
    Guerrier.Take_Damage(Goblin.attack)
    Guerrier.Take_Damage(Goblin.attack)
    Guerrier.Take_Damage(Goblin.attack)
    Guerrier.Take_Damage(Goblin.attack)
    Guerrier.Take_Damage(Goblin.attack)
    Guerrier.Take_Damage(Goblin.attack)
    Guerrier.Take_Damage(Goblin.attack)
    Guerrier.Take_Damage(Goblin.attack)
    #is_alive(Guerrier)
    print(Guerrier.hp)
    print(Guerrier.is_alive())

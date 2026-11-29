#from classItem import EnemyListDict   # on importe les Item 
#Fichier CLASS Entite
class Entity:
    def __init__(self, name: str, hp: int, attack: int, defense: int):
        
        self.name = name
        self.hp = hp 
        self.hpmax = hp
        self.attack = attack
        self.defense = defense

    def __str__(self):
        return f"{self.name} - PV {self.hp}/{self.hpmax}"       

    def is_alive(self):

        return self.hp > 0


    def Take_Damage(self, degats):

        #self.hp = self.hp - degats
        self.hp = max(self.hp - degats, 0)
        return self.hp        

    def Heal(self, soin):

        self.hp = min(self.hp + soin, self.hpmax)
        return self.hp


    def attack_target(self, target):
        degats = max(self.attack - target.defense, 1)
        target.Take_Damage(degats)
        return degats



    def PlayTurn(self):

        print("rien")
        #enemy attak joueur aleatoire
        #joueur choisis parmi les enemy

if __name__ == "__main__":

    costaud = Entity("Costaud", 100, 10, 50)
    faible = Entity("Faible", 100, 15, 5)
    faible.attack_target(costaud)
    print(costaud.hp)        # attendu : 99 (minimum 1 dégât)

    faible.attack_target(Entity("Mort", 1, 1, 1))
    m = Entity("Mort", 1, 1, 1)
    faible.attack_target(m)
    print(m.hp, m.is_alive())   # attendu : 0 False
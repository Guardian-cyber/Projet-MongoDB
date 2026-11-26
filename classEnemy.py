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
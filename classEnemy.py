from classItem import Item
#fichier class Enemy
class Monster:
    def __init__(self, hp: int, attack: int, defense: int, dropable: int):

        self.hp = hp 
        self.hpmax = hpmax
        self.attack = attack
        self.dropable = dropable

    def drop_loot(self):
        
        self.dropable = [Item]  # prend les items de la liste 

        return 

    def PlayTurn(self):
        pass

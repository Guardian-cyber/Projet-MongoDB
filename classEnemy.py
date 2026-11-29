from classItem import Item
from Entity import Entity
#fichier class Enemy
class Enemy(Entity):

    def __init__(self, name: str, hp: int, attack: int, defense: int, dropables: list):
        super().__init__(name, hp, attack, defense)
        self.dropables = dropables
        self.name = name

    def drop_loot(self):
        return self.dropables  # retourne la liste des items que l'ennemi peut dropper


    def PlayTurn(self):
        pass

if __name__ == "__main__":
    goblin = Enemy("Goblin", 50, 10, 5, [])
    print(goblin.name, goblin.hp)
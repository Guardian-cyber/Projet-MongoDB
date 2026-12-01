import pymongo
from classEnemy import Enemy

client = pymongo.MongoClient("mongodb://localhost:27017")
database = client["game_db"]


class Vague:

    def __init__(self, monsters: list, vague_actuel: int = 0):
        self.vague_actuel = vague_actuel
        self.monsters = monsters

    #     +PickEnemies(vague: Vague)
    def PickEnemies(self, database):
        vague = list(database["vagues"].find())
        for doc in vague:
            if doc["start_number"] <= self.vague_actuel <= doc["end_number"]:
                self.monsters = []
                for m in doc["monsters"]:
                    enemy = Enemy(m["name"], m["hp"], m["attack"], m["defense"], [])
                    self.monsters.append(enemy)

    #     +PlayVague(team)
    def PlayVague(self, team):
        while any(m.is_alive() for m in self.monsters) and any(p.is_alive() for p in team):
            for perso in team:
                for monstre in self.monsters:
                    if perso.is_alive() and monstre.is_alive():
                        perso.attack_target(monstre)
                        break
            for monstre in self.monsters:
                for perso in team:
                    if monstre.is_alive() and perso.is_alive():
                        monstre.attack_target(perso)
                        break
        return any(p.is_alive() for p in team)

    #     +GetDifficulty() int
    def GetDifficulty(self):
        lap = (self.vague_actuel - 1) // 3 + 1
        return min(lap, 10)
        #return self.vague_actuel // self.get_max_waves(db)


if __name__ == "__main__":
    from classCharacter import Character

    for n in (1, 3, 7, 14, 31):
        print(n, Vague([], n).GetDifficulty())

    vague = Vague([], 1)
    vague.PickEnemies(database)
    team = [Character("Guerrier", 100, 15, 10), Character("Mage", 80, 20, 5)]
    print(vague.PlayVague(team))
    print([m.hp for m in vague.monsters])













#sauvegarde de l'ancien code.
# class Vague:

#     def __init__(self, monsters: list, vague_actuel: int = 0):
#         self.vague_actuel = vague_actuel
#         self.monsters = monsters
#     #     +int vague_actuel
#     #     +List~Enemy~ monsters

#     #     +PickEnemies(vague: Vague)
#     def PickEnemies(self):
#         # On récupère les monstres de la vague actuelle par rapport a la difficulté
#         pass
#     #     +PlayVague(team)
#     def PlayVague(self, team):
#         #si les monstres sont tous morts, on passe à la vague suivante
#         if all(monster.hp <= 0 for monster in self.monsters):
#             self.vague_actuel += 1
#             print(f"Vague {self.vague_actuel} terminée !")
#             # On récupère la nouvelle vague
#             if self.vague_actuel < len(VagueList):
#                 self.monsters = VagueList[self.vague_actuel].monsters
#                 print(f"Nouvelle vague : {self.vague_actuel + 1}")
#             else:
#                 print("Toutes les vagues sont terminées !")


#     #     +GetDifficulty() int
#     def GetDifficulty(self):
#         # On récupère la difficulté de la vague actuelle par rapport au nombre de vagues terminées
#         if self.vague_actuel < len(DifficultyList):
#             return DifficultyList[self.vague_actuel]

# #recuperer les vagues de la base de données
# VagueList = list(database["vagues"].find())
# doc["start_number"]
# print(VagueList)

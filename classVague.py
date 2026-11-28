import pymongo
client = pymongo.MongoClient("mongodb://localhost:27017")
database = client["game_db"]

    vague = list(database["vagues"].find())
    print(vague)

class Vague:

    def __init__(self, monsters: list, vague_actuel: int = 0):
        self.vague_actuel = vague_actuel
        self.monsters = monsters
    #     +int vague_actuel
    #     +List~Enemy~ monsters

    #     +PickEnemies(vague: Vague)
    def PickEnemies(self, database):
        # 1. récupérer la liste depuis la base   ← brique 1
        vague = list(database["vagues"].find())
        # 2. boucle for sur cette liste          ← comme dans le test
        for doc in vague:
            # 3. if + condition avec self.vague_actuel  ← comme dans le test
            if doc["start_number"] <= self.vague_actuel <= doc["end_number"]:
                # si ça correspond : ranger les monstres dans self.monsters
                self.monsters = doc["monsters"]
                

        pass
    #     +PlayVague(team)
    def PlayVague(self, team):
        pass


    #     +GetDifficulty() int
    def GetDifficulty(self):
        pass    

if __name__=="main":
    vague = Vague([], 7)
    vague.PickEnemies(database)
    print(vague.monsters)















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

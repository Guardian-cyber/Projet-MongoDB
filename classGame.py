import pymongo
from classPlayer import Player
from classVague import Vague

client = pymongo.MongoClient("mongodb://localhost:27017")
database = client["game_db"]


class Game:

    def __init__(self, player):
        self.player = player
        self.vague = Vague([], 1)

    def LaunchGame(self):
        while self.player.IsTeamAlive() and self.vague.vague_actuel <= 30:
            self.vague.PickEnemies(database)
            self.vague.PlayVague(self.player.team)
            if self.player.IsTeamAlive():
                self.player.score += 1
                self.vague.vague_actuel += 1
        database["scores"].insert_one(
            {"player_name": self.player.name, "waves": self.player.score})


if __name__ == "__main__":
    joueur = Player("Test")
    joueur.CreateTeam(database)
    jeu = Game(joueur)
    jeu.LaunchGame()
    print(joueur.score)
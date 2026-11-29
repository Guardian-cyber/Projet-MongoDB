from classCharacter import Character
from affichage import Affichage
from vue import VueSelectionEquipe

class Player:

    def __init__(self, name: str):
        self.name = name
        self.score = 0
        self.team = []
        self.inventory = []

    def CreateTeam(self, database):
        docs = list(database["characters"].find())
        disponibles = []
        for doc in docs:
            perso = Character(doc["name"], doc["hp"], doc["attack"], doc["defense"])
            disponibles.append(perso)

        while len(self.team) < 3:
            vue = VueSelectionEquipe(self.team, disponibles)
            choix = Affichage.display_vue(vue, len(disponibles))
            if choix is not None:
                self.team.append(disponibles[choix])
                disponibles.pop(choix)

    def IsTeamAlive(self):
        for perso in self.team:
            if perso.is_alive():
                return True
        return False
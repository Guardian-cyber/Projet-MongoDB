from classItem import Item
from Entity import Entity
from affichage import Affichage
from vue import VueTourJoueur, VueChoixCible
import os
import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017")
database = client["game_db"]

#fichier class charactee
class Character(Entity):

    def __init__(self,name: str, hp: int, attack: int, defense: int):

        super().__init__(name, hp, attack, defense)
        self.equipement = []  # liste des equipements que le joueur a peu equipé

    # +List~Equipable~ equipement(liste des equipements que le joueur a peu equipé)
    @property
    def attack(self):
        return self._attack + self.bonus_attack()    

    @attack.setter
    def attack(self, value):
        self._attack = value

    @property
    def defense(self):
        return self._defense + self.bonus_defense()

    @defense.setter
    def defense(self, value):
        self._defense = value

    # +/attack: int (modificateur d'attaque du joueur parr rapport a son equipement equipé) 
    def bonus_attack(self):
        bonus = 0
        for item in self.equipement:
            bonus += item.effect.get("attack", 0)
        return bonus


    # +/defense: int (modificateur de defense du joueur parr rapport a son equipement equipé)
    def bonus_defense(self):
        bonus = 0
        for item in self.equipement:
            bonus += item.effect.get("defense", 0)
        return bonus


    # +EquipItem(item: Equipable) (ajoute un equipement a la liste d'equipement du joueur)
    def EquipItem(self, item):
        return self.equipement.append(item)

    # +UnequipItem(item: Equipable) ( retire un equipement de la liste d'equipement du joueur)
    def UnequipItem(self, item):
        return self.equipement.remove(item)

    # +IsSlotAvailable(item_type: String) bool ( verifie si le slot d'equipement est disponible pour equiper un item)
    def IsSlotAvailable(self, item_type):
        for item in self.equipement:
            if item.item_type == item_type:
                return False
        return True

    # +GetEquipment(item_type: String) Equipable ()
    def GetEquipment(self, item_type):
        for item in self.equipement:
            if item.item_type == item_type:
                return item
        return None

    # +ProjectDamage(target: Entity) int 
    def ProjectDamage(self, target):
        degats = max(self.attack - target.defense, 1)
        return degats
        
    # +PlayTurn() «override» (gère le tour du joueur, permet de choisir une action a effectuer (attaquer, utiliser un objet, etc.))
    def PlayTurn(self):
        vue = VueTourJoueur(team, self, ennemis)
        action = Affichage.display_vue(vue, 3)
        if action == 0:
            vue_cible = VueChoixCible(team, self, ennemis)
            choix = Affichage.display_vue(vue_cible, len(ennemis))
            if choix is not None:
                self.attack_target(ennemis[choix])

        

#Test de code & base de donnée
if __name__ == "__main__":


    doc_perso = database["characters"].find_one({"name": "Guerrier"})
    doc_item = database["items"].find_one({"name": "Bouclier en bois"})

    personnage = Character(doc_perso["name"],
                 doc_perso["hp"],
                 doc_perso["attack"],
                 doc_perso["defense"])      

    item = Item(doc_item["name"],
                doc_item["item_type"],
                doc_item["rarity"],
                doc_item["consumable"],
                doc_item["effect"]) 

    goblin = Entity("Goblin", 50, 10, 5)
    print(personnage.ProjectDamage(goblin))
    print(goblin.hp)

    print(personnage.defense)      
    personnage.EquipItem(item)   
    print(personnage.defense)  

    personnage.EquipItem(item)
    print(personnage.GetEquipment("armure").name)   # Bouclier en bois
    print(personnage.GetEquipment("arme"))  


#fonction (enderscore, enderscore) pour modifier les equipement et object en chaine de charatere pour qu eça marche avec le code.
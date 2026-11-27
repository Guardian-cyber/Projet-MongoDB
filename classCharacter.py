from classItem import Item
from Entity import Entity
#fichier class charactee
class Character(Entity):

    def __init__(self,name: str, hp: int, attack: int, defense: int):

        super().__init__(name, hp, attack, defense)
        self.equipement = []  # liste des equipements que le joueur a peu equipé


    # +List~Equipable~ equipement(liste des equipements que le joueur a peu equipé)
    

    # +/attack: int (modificateur d'attaque du joueur parr rapport a son equipement equipé)


    # +/defense: int (modificateur de defense du joueur parr rapport a son equipement equipé)


    # +EquipItem(item: Equipable) (ajoute un equipement a la liste d'equipement du joueur)
    def EquipItem(self, item):
        return self.equipement.append(item)

    # +UnequipItem(item: Equipable) ( retire un equipement de la liste d'equipement du joueur)
    def UnequipItem(self, item):
        return self.equipement.remove(item)
    # +IsSlotAvailable(slot_name: String) bool ( verifie si le slot d'equipement est disponible pour equiper un item)
    def IsSlotAvailable(self, slot_name):
        for item in self.equipement:
            if item.slot == slot_name:
                return False
        return True

    # +GetEquipment(slot_name: String) Equipable ()
    # +ProjectDamage(target: Entity) int (calcule les degats que le joueur infligera a la cible en fonction de son equipement et de ses stats)
    # +PlayTurn() «override» (gère le tour du joueur, permet de choisir une action a effectuer (attaquer, utiliser un objet, etc.))

#fonction (enderscore, enderscore) pour modifier les equipement et object en chaine de charatere pour qu eça marche avec le code.
class Item:
    def __init__(self, name: str, item_type: str, rarity: str, description: str, droprate: float, consumable: bool, effect: dict):
        self.name = name
        self.item_type = item_type
        self.rarity = rarity
        self.description = description
        self.droprate = droprate
        self.consumable = consumable
        self.effect = effect  

    def __dict__(self):
        return {
            "name": self.name,
            "item_type": self.item_type,
            "rarity": self.rarity,
            "description": self.description,
            "droprate": self.droprate,
            "consumable": self.consumable,
            "effect": self.effect
        }
    
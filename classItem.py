class Item:
    def __init__(self, name: str, item_type: str, rarity: str, consumable: bool, effect: dict, droprate: float = 0.0, description: str = ""):
        self.name = name
        self.item_type = item_type
        self.rarity = rarity
        self.droprate = droprate
        self.consumable = consumable
        self.effect = effect
        self.stats = effect
        self.description = description

    def __str__(self):
        return self.name

    def __dict__(self):
        return {
            "name": self.name,
            "item_type": self.item_type,
            "rarity": self.rarity,
            "droprate": self.droprate,
            "consumable": self.consumable,
            "effect": self.effect
        }
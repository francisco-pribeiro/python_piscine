from abc import ABC, abstractmethod
from enum import Enum


class Card(ABC):
    class Rarity(Enum):
        COMMON = "Common"
        UNCOMMON = "Uncommon"
        RARE = "Rare"
        LEGENDARY = "Legendary"

    VALID_RARITIES = {entry.value for entry in Rarity}

    def __init__(self, name: str, cost: int, rarity: str):
        if not isinstance(cost, int) or cost < 0:
            raise ValueError("Cost must be a non-negative integer")

        if isinstance(rarity, self.Rarity):
            normalized_rarity = rarity.value
        elif isinstance(rarity, str) and rarity in self.VALID_RARITIES:
            normalized_rarity = rarity
        else:
            raise ValueError(
                f"Invalid rarity: '{rarity}'. "
                f"Must be one of {self.VALID_RARITIES}"
            )

        self.name = name
        self.cost = cost
        self.rarity = normalized_rarity

    @abstractmethod
    def play(self, game_state: dict) -> dict:
        pass

    def get_card_info(self) -> dict:
        return {
            "name": self.name,
            "cost": self.cost,
            "rarity": self.rarity
        }

    def is_playable(self, available_mana: int) -> bool:
        return available_mana >= self.cost

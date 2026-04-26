import random
from typing import Union

from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex3.CardFactory import CardFactory


class FantasyCardFactory(CardFactory):
    _CREATURES = [
        {"name": "fire_elemental", "cost": 4, "rarity": "Rare",
         "attack": 5, "health": 4},
        {"name": "ice_elemental", "cost": 4, "rarity": "Rare",
         "attack": 4, "health": 5},
        {"name": "lightning_elemental", "cost": 4, "rarity": "Rare",
         "attack": 6, "health": 3},
    ]
    _SPELLS = [
        {"name": "ice_storm", "cost": 4, "rarity": "Rare",
         "effect_type": "damage"},
        {"name": "lightning_bolt", "cost": 3, "rarity": "Uncommon",
         "effect_type": "damage"},
    ]
    _ARTIFACTS = [
        {"name": "crystal_staff", "cost": 3, "rarity": "Rare",
         "durability": 4, "effect": "Permanent: +2 spell damage"},
        {"name": "enchanted_ring", "cost": 2, "rarity": "Uncommon",
         "durability": 6, "effect": "Permanent: Draw 1 extra card per turn"},
        {"name": "power_crystal", "cost": 4, "rarity": "Rare",
         "durability": 3, "effect": "Permanent: +3 mana capacity"},
    ]

    def _pick_creature_data(
        self, name_or_power: Union[str, int, None]
    ) -> dict:
        if isinstance(name_or_power, str):
            for c in self._CREATURES:
                if c["name"] == name_or_power.lower():
                    return c
        return random.choice(self._CREATURES)

    def _pick_spell_data(
        self, name_or_power: Union[str, int, None]
    ) -> dict:
        if isinstance(name_or_power, str):
            for s in self._SPELLS:
                if s["name"] == name_or_power.lower():
                    return s
        return random.choice(self._SPELLS)

    def _pick_artifact_data(
        self, name_or_power: Union[str, int, None]
    ) -> dict:
        if isinstance(name_or_power, str):
            for a in self._ARTIFACTS:
                if a["name"] == name_or_power.lower():
                    return a
        return random.choice(self._ARTIFACTS)

    def create_creature(
        self, name_or_power: Union[str, int, None] = None
    ) -> CreatureCard:
        d = self._pick_creature_data(name_or_power)
        return CreatureCard(
            d["name"].capitalize(),
            d["cost"],
            d["rarity"],
            d["attack"],
            d["health"],
        )

    def create_spell(
        self, name_or_power: Union[str, int, None] = None
    ) -> SpellCard:
        d = self._pick_spell_data(name_or_power)
        return SpellCard(
            d["name"].capitalize(),
            d["cost"],
            d["rarity"],
            d["effect_type"],
        )

    def create_artifact(
        self, name_or_power: Union[str, int, None] = None
    ) -> ArtifactCard:
        d = self._pick_artifact_data(name_or_power)
        return ArtifactCard(
            d["name"].capitalize(),
            d["cost"],
            d["rarity"],
            d["durability"],
            d["effect"],
        )

    def create_themed_deck(self, size: int) -> dict:
        cards = []
        for _ in range(size):
            choice = random.choice(["creature", "spell", "artifact"])
            if choice == "creature":
                cards.append(self.create_creature())
            elif choice == "spell":
                cards.append(self.create_spell())
            else:
                cards.append(self.create_artifact())
        return {"deck": cards, "size": len(cards)}

    def get_supported_types(self) -> dict:
        return {
            "creatures": [c["name"] for c in self._CREATURES],
            "spells": [s["name"] for s in self._SPELLS],
            "artifacts": [a["name"] for a in self._ARTIFACTS],
        }

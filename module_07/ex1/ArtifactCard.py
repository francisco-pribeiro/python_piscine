from typing import Any

from ex0.Card import Card


class ArtifactCard(Card):
    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        durability: int,
        effect: str,
    ):
        super().__init__(name, cost, rarity)
        if not isinstance(durability, int) or durability <= 0:
            raise ValueError("durability must be a positive integer")
        if not isinstance(effect, str) or not effect.strip():
            raise ValueError("effect must be a non-empty string")

        self.durability = durability
        self.effect = effect

    def play(self, game_state: dict) -> dict[str, Any]:
        try:
            current_mana = game_state["current_mana"]
            active_artifacts = game_state["active_artifacts"]
        except KeyError as exc:
            return {"error": f"Missing game state key: {exc.args[0]}"}

        if not isinstance(current_mana, int):
            return {"error": "current_mana must be an int"}
        if not isinstance(active_artifacts, list):
            return {"error": "active_artifacts must be a list"}
        if not self.is_playable(current_mana):
            return {"error": "Not enough mana to play this card"}

        game_state["current_mana"] = current_mana - self.cost
        active_artifacts.append(self)

        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": self.effect,
            "result": "Artifact enters play and remains active",
        }

    def activate_ability(self) -> dict[str, Any]:
        if self.durability <= 0:
            return {
                "artifact": self.name,
                "active": False,
                "description": (
                    "Artifact is broken and can no longer be activated"
                ),
            }

        return {
            "artifact": self.name,
            "active": self.durability > 0,
            "remaining_durability": self.durability,
            "effect_triggered": self.effect,
        }
        self.durability -= 1

    def get_card_info(self) -> dict:
        basic = super().get_card_info()
        basic["type"] = "Artifact"
        basic["durability"] = self.durability
        basic["effect"] = self.effect
        return basic

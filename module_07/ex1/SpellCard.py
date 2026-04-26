from typing import Any

from ex0.Card import Card
from enum import Enum


class SpellCard(Card):

    class EffectType(Enum):
        DAMAGE = "damage"
        HEAL = "heal"
        BUFF = "buff"
        DEBUFF = "debuff"

    VALID_EFFECT_TYPES = {effect.value for effect in EffectType}

    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        super().__init__(name, cost, rarity)
        if not isinstance(effect_type, str):
            raise ValueError("effect_type must be a string")

        normalized_effect = effect_type.strip().lower()
        if normalized_effect not in self.VALID_EFFECT_TYPES:
            raise ValueError(
                f"Invalid effect_type: {effect_type}. "
                f"Must be one of {sorted(self.VALID_EFFECT_TYPES)}"
            )
        self.effect_type = normalized_effect

    def play(self, game_state: dict) -> dict[str, Any]:
        try:
            current_mana = game_state["current_mana"]
            discard_pile = game_state["discard_pile"]
        except KeyError as exc:
            return {"error": f"Missing game state key: {exc.args[0]}"}

        if not isinstance(current_mana, int):
            return {"error": "current_mana must be an int"}
        if not isinstance(discard_pile, list):
            return {"error": "discard_pile must be a list"}
        if not self.is_playable(current_mana):
            return {"error": "Not enough mana to play this card"}

        # If deck list is provided in game_state, remove spell on use.
        deck = game_state.get("deck")
        if isinstance(deck, list) and self in deck:
            deck.remove(self)

        game_state["current_mana"] = current_mana - self.cost
        discard_pile.append(self)

        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect_type": self.effect_type,
            "result": "Spell resolved and moved to discard pile",
        }

    def resolve_effect(self, targets: list) -> dict[str, Any]:
        if not isinstance(targets, list):
            return {"error": "targets must be a list"}

        if self.effect_type == "damage":
            return {
                "effect": "damage",
                "targets_affected": len(targets),
                "description": "Deals spell damage to target(s)",
            }
        if self.effect_type == "heal":
            return {
                "effect": "heal",
                "targets_affected": len(targets),
                "description": "Restores health to target(s)",
            }
        if self.effect_type == "buff":
            return {
                "effect": "buff",
                "targets_affected": len(targets),
                "description": "Applies a positive enhancement",
            }

        return {
            "effect": "debuff",
            "targets_affected": len(targets),
            "description": "Applies a weakening status",
        }

    def get_card_info(self) -> dict:
        basic = super().get_card_info()
        basic["type"] = "Spell"
        basic["effect_type"] = self.effect_type
        return basic

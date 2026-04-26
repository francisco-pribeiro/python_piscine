from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class EliteCard(Card, Combatable, Magical):
    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        attack_power: int,
        defense_power: int,
        health: int,
        mana_pool: int,
        spell_power: int,
    ):
        super().__init__(name, cost, rarity)

        if not isinstance(attack_power, int) or attack_power <= 0:
            raise ValueError("attack_power must be a positive integer")
        if not isinstance(defense_power, int) or defense_power < 0:
            raise ValueError("defense_power must be a non-negative integer")
        if not isinstance(health, int) or health <= 0:
            raise ValueError("health must be a positive integer")
        if not isinstance(mana_pool, int) or mana_pool < 0:
            raise ValueError("mana_pool must be a non-negative integer")
        if not isinstance(spell_power, int) or spell_power <= 0:
            raise ValueError("spell_power must be a positive integer")

        self.attack_power = attack_power
        self.defense_power = defense_power
        self.health = health
        self.mana_pool = mana_pool
        self.spell_power = spell_power

    def play(self, game_state: dict) -> dict:
        try:
            current_mana = game_state["current_mana"]
            battlefield = game_state["battlefield"]
        except KeyError as exc:
            return {"error": f"Missing game state key: {exc.args[0]}"}

        if not isinstance(current_mana, int):
            return {"error": "current_mana must be an int"}
        if not isinstance(battlefield, list):
            return {"error": "battlefield must be a list"}
        if not self.is_playable(current_mana):
            return {"error": "Not enough mana to play this card"}

        battlefield.append(self)
        game_state["current_mana"] = current_mana - self.cost

        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": (
                "Elite card enters battlefield "
                "with combat and magic abilities"
            ),
        }

    def attack(self, target) -> dict:
        target_name = getattr(target, "name", str(target))
        return {
            "attacker": self.name,
            "target": target_name,
            "damage": self.attack_power,
            "combat_type": "melee",
        }

    def defend(self, incoming_damage: int) -> dict:
        if not isinstance(incoming_damage, int) or incoming_damage < 0:
            return {"error": "incoming_damage must be a non-negative int"}

        damage_blocked = min(self.defense_power, incoming_damage)
        damage_taken = max(0, incoming_damage - self.defense_power)
        self.health -= damage_taken

        return {
            "defender": self.name,
            "damage_taken": damage_taken,
            "damage_blocked": damage_blocked,
            "still_alive": self.health > 0,
        }

    def get_combat_stats(self) -> dict:
        return {
            "attack_power": self.attack_power,
            "defense_power": self.defense_power,
            "health": self.health,
        }

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        if not isinstance(spell_name, str) or not spell_name.strip():
            return {"error": "spell_name must be a non-empty string"}
        if not isinstance(targets, list):
            return {"error": "targets must be a list"}

        mana_used = self.spell_power
        self.mana_pool -= mana_used

        normalized_targets = [
            getattr(target, "name", str(target))
            for target in targets
        ]

        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": normalized_targets,
            "mana_used": mana_used,
        }

    def channel_mana(self, amount: int) -> dict:
        if not isinstance(amount, int) or amount <= 0:
            return {"error": "amount must be a positive int"}

        self.mana_pool += amount
        return {
            "channeled": amount,
            "total_mana": self.mana_pool,
        }

    def get_magic_stats(self) -> dict:
        return {
            "mana_pool": self.mana_pool,
            "spell_power": self.spell_power,
        }

    def get_card_info(self) -> dict:
        base_info = super().get_card_info()
        base_info["type"] = "Elite"
        base_info["combat"] = self.get_combat_stats()
        base_info["magic"] = self.get_magic_stats()
        return base_info

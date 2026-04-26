from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    _BASE_RATING = 1200
    _WIN_DELTA = 16
    _LOSS_DELTA = 16

    def __init__(
        self,
        name: str,
        cost: int,
        rarity: str,
        attack_power: int,
        defense_power: int,
        health: int,
        card_id: str,
    ):
        super().__init__(name, cost, rarity)

        if not isinstance(attack_power, int) or attack_power <= 0:
            raise ValueError("attack_power must be a positive integer")
        if not isinstance(defense_power, int) or defense_power < 0:
            raise ValueError(
                "defense_power must be a non-negative integer"
            )
        if not isinstance(health, int) or health <= 0:
            raise ValueError("health must be a positive integer")
        if not isinstance(card_id, str) or not card_id.strip():
            raise ValueError("card_id must be a non-empty string")

        self.attack_power = attack_power
        self.defense_power = defense_power
        self.health = health
        self.card_id = card_id
        self._wins = 0
        self._losses = 0
        self._rating = self._BASE_RATING

    # --- Card abstract method ---

    def play(self, game_state: dict) -> dict:
        try:
            current_mana = game_state["current_mana"]
            battlefield = game_state["battlefield"]
        except KeyError as exc:
            return {"error": f"Missing game state key: {exc.args[0]}"}

        if not self.is_playable(current_mana):
            return {"error": "Not enough mana to play this card"}

        battlefield.append(self)
        game_state["current_mana"] = current_mana - self.cost
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Tournament card enters battlefield",
        }

    # --- Combatable abstract methods ---

    def attack(self, target) -> dict:
        target_name = getattr(target, "name", str(target))
        return {
            "attacker": self.name,
            "target": target_name,
            "damage": self.attack_power,
            "combat_type": "tournament",
        }

    def defend(self, incoming_damage: int) -> dict:
        if not isinstance(incoming_damage, int) or incoming_damage < 0:
            return {"error": "incoming_damage must be a non-negative int"}

        blocked = min(self.defense_power, incoming_damage)
        taken = max(0, incoming_damage - self.defense_power)
        self.health -= taken
        return {
            "defender": self.name,
            "damage_taken": taken,
            "damage_blocked": blocked,
            "still_alive": self.health > 0,
        }

    def get_combat_stats(self) -> dict:
        return {
            "attack_power": self.attack_power,
            "defense_power": self.defense_power,
            "health": self.health,
        }

    # --- Rankable abstract methods ---

    def calculate_rating(self) -> int:
        return self._rating

    def update_wins(self, wins: int) -> None:
        self._wins += wins
        self._rating += self._WIN_DELTA * wins

    def update_losses(self, losses: int) -> None:
        self._losses += losses
        self._rating -= self._LOSS_DELTA * losses
        if self._rating < 0:
            self._rating = 0

    def get_rank_info(self) -> dict:
        return {
            "card_id": self.card_id,
            "name": self.name,
            "rating": self._rating,
            "wins": self._wins,
            "losses": self._losses,
        }

    def get_tournament_stats(self) -> dict:
        return {
            "name": self.name,
            "card_id": self.card_id,
            "rating": self._rating,
            "record": f"{self._wins}-{self._losses}",
            "interfaces": ["Card", "Combatable", "Rankable"],
        }

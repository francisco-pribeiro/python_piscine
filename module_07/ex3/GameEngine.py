from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:
    def __init__(self):
        self._factory: CardFactory
        self._strategy: GameStrategy
        self._turns_simulated: int = 0
        self._total_damage: int = 0
        self._cards_created: int = 0

    def configure_engine(
        self, factory: CardFactory, strategy: GameStrategy
    ) -> None:
        self._factory = factory
        self._strategy = strategy

    def simulate_turn(self) -> dict:
        if self._factory is None or self._strategy is None:
            return {"error": "Engine not configured"}

        deck_result = self._factory.create_themed_deck(3)
        hand = deck_result["deck"]
        self._cards_created += len(hand)

        battlefield = []
        result = self._strategy.execute_turn(hand, battlefield)

        damage = result.get("actions", {}).get("damage_dealt", 0)
        self._total_damage += damage
        self._turns_simulated += 1

        hand_summary = [
            f"{c.name} ({c.cost})" for c in hand
        ]
        result["hand"] = hand_summary
        return result

    def get_engine_status(self) -> dict:
        return {
            "turns_simulated": self._turns_simulated,
            "strategy_used": (
                self._strategy.get_strategy_name()
                if self._strategy else None
            ),
            "total_damage": self._total_damage,
            "cards_created": self._cards_created,
        }

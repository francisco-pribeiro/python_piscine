from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: list) -> list:
        return available_targets[:]

    def execute_turn(self, hand: list, battlefield: list) -> dict:

        sorted_hand = sorted(
            hand, key=lambda c: getattr(c, "attack", 0), reverse=True
        )
        sorted_hand = sorted(sorted_hand, key=lambda c: c.cost)
        cards_played = []
        mana_used = 0
        available_mana = sum(c.cost for c in sorted_hand)

        for card in sorted_hand:
            cards_played.append(card.name)
            mana_used += card.cost
            available_mana -= card.cost

        targets = self.prioritize_targets(battlefield)
        if not targets:
            targets = ["Enemy Player"]

        damage_dealt = sum(
            getattr(c, "attack", 0)
            for c in sorted_hand
            if c.name in cards_played
        )

        return {
            "strategy": self.get_strategy_name(),
            "actions": {
                "cards_played": cards_played,
                "mana_used": mana_used,
                "targets_attacked": targets,
                "damage_dealt": damage_dealt,
            },
        }

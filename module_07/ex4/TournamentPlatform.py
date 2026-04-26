from ex4.TournamentCard import TournamentCard


class TournamentPlatform:
    def __init__(self):
        self._cards: dict[str, TournamentCard] = {}
        self._matches: list[dict] = []

    def register_card(self, card: TournamentCard) -> str:
        if not isinstance(card, TournamentCard):
            raise TypeError("card must be a TournamentCard instance")
        self._cards[card.card_id] = card
        return card.card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        if card1_id not in self._cards:
            return {"error": f"Card '{card1_id}' not registered"}
        if card2_id not in self._cards:
            return {"error": f"Card '{card2_id}' not registered"}

        card1 = self._cards[card1_id]
        card2 = self._cards[card2_id]

        if card1.attack_power >= card2.attack_power:
            winner, loser = card1, card2
        else:
            winner, loser = card2, card1

        winner.update_wins(1)
        loser.update_losses(1)

        result = {
            "winner": winner.card_id,
            "loser": loser.card_id,
            "winner_rating": winner.calculate_rating(),
            "loser_rating": loser.calculate_rating(),
        }
        self._matches.append(result)
        return result

    def get_leaderboard(self) -> list:
        sorted_cards = sorted(
            self._cards.values(),
            key=lambda c: c.calculate_rating(),
            reverse=True,
        )
        board = []
        for rank, card in enumerate(sorted_cards, start=1):
            info = card.get_rank_info()
            board.append({
                "rank": rank,
                "name": info["name"],
                "rating": info["rating"],
                "record": f"{info['wins']}-{info['losses']}",
            })
        return board

    def generate_tournament_report(self) -> dict:
        ratings = [
            c.calculate_rating() for c in self._cards.values()
        ]
        avg_rating = (
            sum(ratings) // len(ratings) if ratings else 0
        )
        return {
            "total_cards": len(self._cards),
            "matches_played": len(self._matches),
            "avg_rating": avg_rating,
            "platform_status": "active",
        }

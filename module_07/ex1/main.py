from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from ex1.Deck import Deck


def main() -> None:

    print("\n=== DataDeck Deck Builder ===\n")
    print("Building deck with different card types...")

    deck = Deck()

    try:
        lightning_bolt = SpellCard("Lightning Bolt", 3, "Uncommon", "damage")
        deck.add_card(lightning_bolt)
    except ValueError as exc:
        print(f"Could not create one card: {exc}")

    try:
        mana_crystal = ArtifactCard("Mana Crystal", 2, "Rare", 3,
                                    "Permanent: +1 mana per turn")
        deck.add_card(mana_crystal)
    except ValueError as exc:
        print(f"Could not create one card: {exc}")

    try:
        fire_dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
        deck.add_card(fire_dragon)
    except ValueError as exc:
        print(f"Could not create one card: {exc}")

    print(f"Deck stats: {deck.get_deck_stats()}")

    print("\nDrawing and playing cards:\n")
    game_state = {
        "current_mana": 10,
        "battlefield": [],
        "active_artifacts": [],
        "discard_pile": [],
    }

    while True:
        try:
            drawn = deck.draw_card()
        except IndexError:
            break

        card_type = drawn.__class__.__name__.replace("Card", "")
        print(f"Drew: {drawn.name} ({card_type})")
        drawn.play(game_state)

        if isinstance(drawn, SpellCard):
            effect_descriptions = {
                "damage": f"Deal {drawn.cost} damage to target",
                "heal": f"Restore {drawn.cost} health to target",
                "buff": "Apply buff to target",
                "debuff": "Apply debuff to target",
            }
            play_result = {
                "card_played": drawn.name,
                "mana_used": drawn.cost,
                "effect": effect_descriptions.get(
                    drawn.effect_type)
            }
        elif isinstance(drawn, ArtifactCard):
            play_result = {
                "card_played": drawn.name,
                "mana_used": drawn.cost,
                "effect": drawn.effect,
            }
        else:
            play_result = {
                "card_played": drawn.name,
                "mana_used": drawn.cost,
                "effect": "Creature summoned to battlefield",
            }

        print(f"Play result: {play_result}\n")

    print("Polymorphism in action: "
          "Same interface, different card behaviors!")


if __name__ == "__main__":
    main()

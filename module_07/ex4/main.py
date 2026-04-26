from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform


def main() -> None:
    print("=== DataDeck Tournament Platform ===\n")

    platform = TournamentPlatform()

    print("Registering Tournament Cards...\n")

    fire_dragon = TournamentCard(
        "Fire Dragon", 5, "Legendary",
        attack_power=7, defense_power=4, health=8,
        card_id="dragon_001",
    )
    ice_wizard = TournamentCard(
        "Ice Wizard", 4, "Rare",
        attack_power=5, defense_power=3, health=6,
        card_id="wizard_001",
    )

    platform.register_card(fire_dragon)
    platform.register_card(ice_wizard)

    for card in [fire_dragon, ice_wizard]:
        stats = card.get_tournament_stats()
        print(f"{stats['name']} (ID: {stats['card_id']}):")
        print(f"- Interfaces: {stats['interfaces']}")
        print(f"- Rating: {stats['rating']}")
        print(f"- Record: {stats['record']}\n")

    print("Creating tournament match...")
    match_result = platform.create_match("dragon_001", "wizard_001")
    print(f"Match result: {match_result}\n")

    print("Tournament Leaderboard:")
    for entry in platform.get_leaderboard():
        print(
            f"{entry['rank']}. {entry['name']} - "
            f"Rating: {entry['rating']} ({entry['record']})"
        )

    print("\nPlatform Report:")
    print(platform.generate_tournament_report())

    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()

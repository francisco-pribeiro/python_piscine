from .CreatureCard import CreatureCard


def main() -> None:
    print("\n=== DataDeck Card Foundation ===\n")

    try:
        FireDragon = CreatureCard("Fire Dragon", 5, "outro", 7, 5)
        GoblinWarrior = CreatureCard("Goblin Warrior", 4, "Common", 3, 4)
    except ValueError as e:
        print(f"Incorrect Card Info: {e}")
        return

    print("Testing Abstract Base Class Design:\n")
    print("CreatureCard Info:")
    print(f"{FireDragon.get_card_info()}")

    play_dict = {"battlefield": [], "current_mana": 6}

    print(f"\nPlaying Fire Dragon with "
          f"{play_dict['current_mana']} mana available:")
    print(f"Playable: {FireDragon.is_playable(play_dict['current_mana'])}")
    print(f"Play result: {FireDragon.play(play_dict)}")

    print(f"\n{FireDragon.name} attacks {GoblinWarrior.name}:")
    print("Attack result:", FireDragon.attack_target(GoblinWarrior))

    game_state_test = {"battlefield": [], "current_mana": 3}
    print(f"\nTesting insufficient mana "
          f"({game_state_test['current_mana']} available):")
    print("Playable:", FireDragon.is_playable(game_state_test["current_mana"]))

    print("\nAbstract pattern successfully demonstrated!")


if __name__ == "__main__":
    main()

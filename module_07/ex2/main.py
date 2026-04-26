from ex2.Combatable import Combatable
from ex2.EliteCard import EliteCard
from ex2.Magical import Magical
from ex0.Card import Card


def main() -> None:
    print("\n=== DataDeck Ability System ===\n")

    arcane_warrior = EliteCard(
        "Arcane Warrior",
        4,
        "Rare",
        attack_power=5,
        defense_power=3,
        health=10,
        mana_pool=8,
        spell_power=4,
    )

    card_methods = [
        name for name, val in Card.__dict__.items()
        if callable(val) and not name.startswith('_')
        and not isinstance(val, type)
    ]
    combatable_methods = [
        name for name, val in Combatable.__dict__.items()
        if callable(val) and not name.startswith('_')
    ]
    magical_methods = [
        name for name, val in Magical.__dict__.items()
        if callable(val) and not name.startswith('_')
    ]
    print("EliteCard capabilities:")
    print("- Card:", card_methods)
    print("- Combatable:", combatable_methods)
    print("- Magical:", magical_methods)

    print(f"\nPlaying {arcane_warrior.name} (Elite Card):")

    print("\nCombat phase:")
    print("Attack result:", arcane_warrior.attack("Enemy"))
    print("Defense result:", arcane_warrior.defend(5))

    print("\nMagic phase:")
    print(
        "Spell cast:",
        arcane_warrior.cast_spell("Fireball", ["Enemy1", "Enemy2"]),
    )
    print("Mana channel:", arcane_warrior.channel_mana(3))

    print("\nMultiple interface implementation successful!")


if __name__ == "__main__":
    main()

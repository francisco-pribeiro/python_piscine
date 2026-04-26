from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine


def main() -> None:
    print("=== DataDeck Game Engine ===\n")

    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()
    engine = GameEngine()

    print("Configuring Fantasy Card Game...")
    print(f"Factory: {factory.__class__.__name__}")
    print(f"Strategy: {strategy.get_strategy_name()}")
    supported = factory.get_supported_types()
    print(f"Available types: {supported}\n")

    engine.configure_engine(factory, strategy)

    print("Simulating aggressive turn...")
    result = engine.simulate_turn()

    hand_display = result.get("hand", [])
    print(f"Hand: {hand_display}\n")

    actions = result.get("actions", {})
    print("Turn execution:")
    print(f"Strategy: {result.get('strategy')}")
    print(f"Actions: {actions}\n")

    report = engine.get_engine_status()
    print("Game Report:")
    print(report)

    print(
        "\nAbstract Factory + Strategy Pattern: "
        "Maximum flexibility achieved!"
    )


if __name__ == "__main__":
    main()

from collections.abc import Callable


def mage_counter() -> Callable:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable:
    total = initial_power

    def accumulate(amount: int) -> int:
        nonlocal total
        total += amount
        return total

    return accumulate


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchant(item_name: str) -> str:
        return f'{enchantment_type} {item_name}'
    return enchant


def memory_vault() -> dict[str, Callable]:
    storage: dict = {}

    def store(key: str, value) -> None:
        storage[key] = value

    def recall(key: str):
        return storage.get(key, 'Memory not found')

    return {'store': store, 'recall': recall}


if __name__ == '__main__':
    print("Testing mage counter...")
    # Does not coint because oly inner function counts
    counter_a = mage_counter()
    # v3 change: demonstrate two counters are independent (separate closures)
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")  # must start from 1, not 3

    flaming = enchantment_factory('Flaming')
    frozen = enchantment_factory('Frozen')
    print("\nTesting enchantment factory...")
    print(flaming('Sword'))
    print(frozen('Shield'))
    # print(flaming.__closure__[0].cell_contents)
    # print(frozen.__closure__[0].cell_contents)

    print("\nTesting spell accumulator")
    spell_power = spell_accumulator(50)
    print(f"Base 50, add 10: {spell_power(10)}")
    print(f"Base 50, add 20: {spell_power(20)}")

    print("\nTest memory vault...")
    vault = memory_vault()

    print("before:", vault["recall"]("spell1"))
    vault["store"]("spell1", "Fireball")
    print("after:", vault["recall"]("spell1"))

"""The rule is simple — __closure__ is populated only
when the function references a variable that:

Is not defined inside itself
Is not a global
Comes from an enclosing function's scope
"""

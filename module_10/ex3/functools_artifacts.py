from functools import reduce, partial, lru_cache, singledispatch
import operator
from collections.abc import Callable


# reduce works by applying a function cumulatively to pairs of elements
# left to right, until one value remains:
def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    ops = {
        'add': operator.add,
        'multiply': operator.mul,
        'max': lambda a, b: a if a > b else b,
        'min': lambda a, b: a if a < b else b,
    }
    if operation not in ops:
        raise ValueError(f"Unknown operation: {operation}")
    return reduce(ops[operation], spells)


# functools.partial pre-fill arguments of a function
# crate a special version with fewer arguments to provide later
def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    """Good example is square and cube"""
    """Takes power, element and target - not in partial"""
    return {
        'fire_enchant': partial(base_enchantment, power=50, element='fire'),
        'ice_enchant': partial(base_enchantment, power=50, element='ice'),
        'lightning_enchant': partial(
            base_enchantment, power=50, element='lightning'),
    }


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        return 0
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable:
    @singledispatch
    def cast(spell):
        return 'Unknown spell type'

    @cast.register(int)
    def _(spell: int) -> str:
        return f'Damage spell: {spell} damage'

    @cast.register(str)
    def _(spell: str) -> str:
        return f'Enchantment: {spell}'

    @cast.register(list)
    def _(spell: list) -> str:
        return f'Multi-cast: {len(spell)} spells'

    return cast


if __name__ == '__main__':
    spells = [10, 20, 30, 40]
    print("Testing spell reducer...")
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")
    print(f"Min: {spell_reducer(spells, 'min')}")

    print("\nTesting memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    # print(memoized_fibonacci.cache_info())

    print("\nTesting partial enchanter...")

    def base_enchantment(target: str, power: int, element: str) -> str:
        return f"{element.title()} enchantment on {target} with power {power}"

    enchanted = partial_enchanter(base_enchantment)
    print(enchanted['fire_enchant']('bro'))
    print(enchanted['ice_enchant']('sister'))

    print("\nTesting spell dispatcher...")
    dispatch = spell_dispatcher()
    print(dispatch(25))
    print(dispatch('Invisibility'))
    print(dispatch(['fire', 'ice', 'wind']))
    print(dispatch(3.14))

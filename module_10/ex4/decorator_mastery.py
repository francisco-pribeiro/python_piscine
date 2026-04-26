from functools import wraps
import time
from collections.abc import Callable


def spell_timer(func: Callable) -> Callable:
    @wraps(func)  # copies metadata from func to wrapper
    def wrapper(*args):
        print(f"Casting {func.__name__}...")
        start = time.time()
        result = func(*args)
        tot_time = time.time() - start
        print(f"Spell completed in {tot_time:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args):
            # v3 change: power is always the last arg - works for both
            # instance methods (self, spell_name, power -> args[-1])
            power = args[-1] if args else 0
            if power < min_power:
                return 'Insufficient power for this spell'
            return func(*args)
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args)
                except Exception:
                    print(
                        f"Spell failed, retrying..."
                        f" (attempt {attempt}/{max_attempts})"
                    )
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and all(c.isalpha() or c == ' ' for c in name)

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == '__main__':
    @spell_timer
    def fireball() -> str:
        time.sleep(0.4)
        return "Fireball cast!"
    print("Testing spell timer...")
    result = fireball()
    print(f"Result: {result}")
    # print(f"dec test: {spell_timer(fireball)()}")

# -----------------------------------------------------
    print("\nTesting retrying spell...")

    @retry_spell(max_attempts=3)
    def unstable_spell() -> str:
        raise RuntimeError("Spell backfired!")

    # show all attempts failing
    print(unstable_spell())

    # show successful cast
    @retry_spell(max_attempts=3)
    def lucky_spell() -> str:
        return "Boom Shakalaka! Kaboom !"

    print(lucky_spell())

# --------------------------------------------
    print("\nTesting MageGuild...")
    guild10 = MageGuild()
    print(guild10.validate_mage_name("ValidMage"))
    print(guild10.validate_mage_name("AB"))
    print(guild10.cast_spell("Lightning", 15))
    print(guild10.cast_spell("Fireball", 5))

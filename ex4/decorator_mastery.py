from functools import wraps
from time import time
from typing import Any
from collections.abc import Callable
from string import ascii_letters


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper1(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start = time()
        result = func(*args, **kwargs)
        end = time()
        elapsed_time = end - start
        print(f"Spell completed in {elapsed_time:.3f} seconds")

        return (result)
    return (wrapper1)


def power_validator(min_power: int) -> Callable[..., Any]:

    def factory(func: Callable[..., str]) -> Callable[..., str]:

        @wraps(func)
        def wrapper2(*args: Any, **kwargs: Any) -> str:

            power: int = kwargs["power"] if "power" in kwargs else args[-1]

            if power < min_power:
                return ("Insufficient power for this spell")

            return func(*args, **kwargs)

        return (wrapper2)

    return (factory)


def retry_spell(max_attempts: int) -> Callable[..., Any]:

    def retry(func: Callable[..., Any]) -> Callable[..., Any]:

        @wraps(func)
        def wrapper3(target: str, power: int) -> str:

            attempts: int = 1
            while (attempts <= max_attempts):
                try:
                    res: str = func(target, power)
                    return (res)
                except Exception:
                    if (attempts < max_attempts):
                        print(f"Spell failed, retrying... ("
                              f"{attempts}/{max_attempts})")
                    attempts += 1
            return (f"Spell casting failed after {max_attempts} attempts")

        return (wrapper3)

    return (retry)


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:

        if (len(name) < 3):
            return (False)

        for item in name:
            if item not in (ascii_letters + " "):
                return (False)

        return (True)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return (f"Successfully cast {spell_name} with <{power}> power")


def main() -> None:

    @spell_timer
    def add(a: int, b: int) -> int:
        return (a + b)

    res = add(2, 3)
    print(res)
    print("===============================")

    @power_validator(50)
    def fireball(target: str, power: int) -> str:
        return (
                f"A blazing fireball strikes {target} "
                f"with {power} magical power!"
            )

    print(fireball("enemy", 30))
    print(fireball("enemy", 80))
    print("===============================")

    @retry_spell(3)
    def broken_spell(target: str, power: int) -> str:
        raise ValueError("The spell fizzled")

    print(broken_spell("enemy", 50))
    print("===============================")
    guild = MageGuild()
    print(guild.validate_mage_name("abc"))
    print(guild.validate_mage_name("abc4"))
    print(guild.cast_spell("fireball", 15))
    print(guild.cast_spell("heal", 9))


if (__name__ == "__main__"):
    main()

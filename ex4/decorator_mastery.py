from functools import wraps
from time import time
from typing import Any
from collections.abc import Callable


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
    
    def factory(func: Callable[[str, int], str]) -> Callable[[str, int], str]:

        @wraps(func)
        def wrapper2(target: str, power: int) -> str:

            if (power < min_power):
                return ("Insufficient power for this spell")

            return (func(target, power))

        return (wrapper2)    
           
    return (factory)


def retry_spell(max_attempts: int) -> Callable[..., Any]:

    def retry(func: Callable[..., Any]) -> Callable[..., Any]:

        @wraps(func)
        def wrapper3(target: str, power: int) -> str:

            attempts: int = 1
            while (attempts <= max_attempts):
                try:
                    res = func(target, power)
                    return (res)
                except Exception:
                    if (attempts < max_attempts):
                        print(f"Spell failed, retrying... ({attempts}/{max_attempts})")
                    attempts += 1
            return (f"Spell casting failed after {max_attempts} attempts")

        return (wrapper3)

    return (retry)


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        pass


def main() -> None:
    
    @spell_timer
    def add(a, b):
        return a + b

    res = add(2, b=3)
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

if (__name__ == "__main__"):
    main()


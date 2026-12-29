from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:

    operations = ["add", "multiply", "max", "min"]
    if (len(spells) == 0 or operation not in operations):
        if (operation not in operations):
            print("Error the operation is unknown")
        return (0)

    op: dict[str, Callable[[int, int], int]] = {
        "add": add,
        "multiply": mul,
        "max": max,
        "min": min
    }
    result = reduce(op[operation], spells)
    return (result)


def partial_enchanter(
            base_enchantment: Callable[[int, str, str], str]
        ) -> dict[str, Callable[[int, str, str], str]]:

    fire = partial(base_enchantment, power=50, element="Fire")
    ice = partial(base_enchantment, power=50, element="Ice")
    wind = partial(base_enchantment, power=50, element="Wind")

    three_partials: dict[str, Callable[[int, str, str], str]] = {
        "first": fire,
        "second": ice,
        "third": wind
    }

    return (three_partials)


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if (n < 0):
        return (0)
    if (n < 2):
        return n
    return (memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2))


def spell_dispatcher() -> Callable[[Any], str]:

    @singledispatch
    def dispatcher(x: Any) -> str:
        return ("Unknown spell type")

    @dispatcher.register
    def damage_spell(x: int) -> str:
        return (f"Damage spell: {x} damage")

    @dispatcher.register
    def Enchantment(x: str) -> str:
        return (f"Enchantment: {x}")

    @dispatcher.register(list)
    def multi_cast(x: list[Any]) -> str:
        return (f"Multi-cast: {len(x)} spells")

    return (dispatcher)


def main() -> None:

    numbers = [40, 30, 20, 10]
    print(f"Sum: {spell_reducer(numbers, "add")}")
    print(f"Product: {spell_reducer(numbers, "multiply")}")
    print(f"Max: {spell_reducer(numbers, "max")}")
    print(f"Min: {spell_reducer(numbers, "min")}")
    print(f"operation is unknown: {spell_reducer(numbers, "feiurf")}")
    print(f"spells are empty: {spell_reducer([], "add")}")
    print("==================================")

    def base_enchantmen(power: int, element: str, target: str) -> str:
        return (f"power:{power} element:{element} target:{target}")

    part = partial_enchanter(base_enchantmen)
    print(part["first"](target="max"))
    print(part["second"](target="mid"))
    print(part["third"](target="min"))
    print("==================================")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    print(f"Fib(-5): {memoized_fibonacci(-5)}")
    print("==================================")
    cast = spell_dispatcher()
    print(cast(42))
    print(cast("fireball"))
    print(cast([1, 2, 3]))
    print(cast(3.5))


if (__name__ == "__main__"):
    main()

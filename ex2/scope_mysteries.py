from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable[[], int]:

    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return (count)

    return (counter)


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    total = initial_power

    def total_sum(amount: int) -> int:
        nonlocal total
        total += amount
        return total

    return (total_sum)


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:

    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"

    return (enchant)


def memory_vault() -> dict[str, Callable[..., Any]]:

    storage = {}

    def store(key: Any, value: Any) -> None:

        storage[key] = value

    def recall(key: Any) -> Any:
        if (key not in storage):
            return ("Memory not found")

        else:
            return (storage[key])

    vault: dict[str, Callable[..., Any]] = {
            "store": store,
            "recall": recall
        }

    return (vault)


def main() -> None:

    a = mage_counter()
    b = mage_counter()

    print(a())
    print(a())
    print(b())
    print(a())
    print("====================================")
    spell = spell_accumulator(100) 
    vault["store"]("secret", 42)
    print(vault["recall"]("secret"))
    print(vault["recall"]("unknown"))
    print("Base 100, add 20:", spell(20))
    print("Base 100, add 30:", spell(30))
    print("Base 100, add 50:", spell(50))
    print("====================================")
    fire = enchantment_factory("Flaming")
    print(fire("Sword"))
    print(fire("Shield"))
    print("====================================")
    vault = memory_vault()

    vault["store"]("secret", 42)
    print(vault["recall"]("secret"))
    print(vault["recall"]("unknown"))

    vault["store"]("secret", 100)
    print(vault["recall"]("secret"))

    other = memory_vault()
    print(other["recall"]("secret"))


if (__name__ == "__main__"):
    main()

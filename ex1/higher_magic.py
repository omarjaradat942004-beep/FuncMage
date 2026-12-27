from collections.abc import Callable


def spell_combiner(
    spell1: Callable[[str, int], str],
    spell2: Callable[[str, int], str],
) -> Callable[[str, int], tuple[str, str]]:

    def combined(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))

    return combined


def power_amplifier(
    base_spell: Callable[[str, int], str],
    multiplier: int,
) -> Callable[[str, int], str]:

    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(
    condition: Callable[[str, int], bool],
    spell: Callable[[str, int], str]

) -> Callable[[str, int], str]:

    def new_spell(target: str, power: int) -> str:
        if (condition(target, power)):
            return (spell(target, power))

        else:
            return ("Spell fizzled")

    return new_spell


def spell_sequence(
        spells: list[Callable[[str, int], str]]

) -> Callable[[str, int], list[str]]:

    def all_spells(target: str, power: int) -> list[str]:

        lst = []

        for spell in spells:
            lst.append(spell(target, power))

        return (lst)

    return (all_spells)


def main() -> None:
    def heal(target: str, power: int) -> str:
        return f"Heal restores {target} for {power} HP"

    def fireball(target: str, power: int) -> str:
        return (
            f"A blazing fireball strikes {target} "
            f"with {power} magical power!"
        )

    def ice_spell(target: str, power: int) -> str:
        return f"Ice Spell freezes {target} for {power} ice damage"

    def lightning(target: str, power: int) -> str:
        return f"Lightning strikes {target} for {power} lightning damage"

    def is_strong_enough(target: str, power: int) -> bool:
        return power >= 10

    lst_spells: list[Callable[[str, int], str]] = [
        heal, fireball, ice_spell, lightning
        ]

    comb = spell_combiner(heal, fireball)
    print(comb("Dragon", 50))
    print("================================")
    fire_amp = power_amplifier(fireball, 3)
    print(fire_amp("Dragon", 50))
    print("================================")
    cond = conditional_caster(is_strong_enough, heal)
    print(cond("Dragon", 5))
    print("================================")
    all_spells = spell_sequence(lst_spells)
    print(all_spells("Dragon", 50))


if (__name__ == "__main__"):
    main()

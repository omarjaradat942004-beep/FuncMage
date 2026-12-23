from typing import Any


def artifact_sorter(artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    artifact_sort = sorted(
        artifacts, key=lambda artifact: artifact["power"], reverse=True
    )
    return artifact_sort


def power_filter(mages: list[dict[str, Any]],
                 min_power: int) -> list[dict[str, Any]]:
    pow_filter: list[dict[str, Any]] = list(
        filter(lambda mage: mage["power"] >= min_power, mages)
    )
    return pow_filter


def spell_transformer(spells: list[str]) -> list[str]:
    spells_trans = list(map(lambda spell: "* " + spell + " *", spells))
    return spells_trans


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, int | float]:
    min_power = min(mages, key=lambda mage: mage["power"])
    max_power = max(mages, key=lambda mage: mage["power"])
    sum_power = sum(mage["power"] for mage in mages)
    len_power = len(mages)
    avg_power = round(sum_power / len_power, 2)

    return {
        "max_power": max_power["power"],
        "min_power": min_power["power"],
        "avg_power": avg_power
    }


def main() -> None:
    artifacts = [
        {"name": "Excalibur", "power": 100, "type": "Sword"},
        {"name": "Dragon Shield", "power": 85, "type": "Shield"},
        {"name": "Magic Wand", "power": 70, "type": "Wand"},
        {"name": "Thunder Hammer", "power": 95, "type": "Hammer"},
        {"name": "Fire Ring", "power": 60, "type": "Ring"},
        {"name": "Ice Amulet", "power": 75, "type": "Amulet"},
        {"name": "Golden Bow", "power": 90, "type": "Bow"},
        {"name": "Dark Dagger", "power": 80, "type": "Dagger"}
    ]

    print(artifact_sorter(artifacts))
    print()

    mages = [
        {"name": "Gandalf", "power": 95, "element": "Fire"},
        {"name": "Merlin", "power": 100, "element": "Water"},
        {"name": "Luna", "power": 85, "element": "Ice"},
        {"name": "Zara", "power": 75, "element": "Earth"},
        {"name": "Draco", "power": 90, "element": "Lightning"},
        {"name": "Elara", "power": 80, "element": "Wind"},
        {"name": "Aeris", "power": 88, "element": "Air"},
        {"name": "Shadow", "power": 70, "element": "Dark"},
        {"name": "Solara", "power": 98, "element": "Light"},
        {"name": "Mystic", "power": 65, "element": "Nature"}
    ]

    print(power_filter(mages, 75))
    print()

    spell_names = ["fireball", "heal", "shield"]

    print(spell_transformer(spell_names))
    print()
    print(mage_stats(mages))


if (__name__ == "__main__"):
    main()

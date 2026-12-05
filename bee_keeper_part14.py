# === Stage 14: Массовое обновление ===
# Project: BeeKeeper
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Hive:
    name: str
    breed: str
    strength: int
    inspection_date: date = field(default=None)


@dataclass
class Preview:
    hive: Hive
    field: str
    old_value: object
    new_value: object


def matches_condition(hive: Hive, condition) -> bool:
    try:
        return bool(condition(hive))
    except Exception:
        return False


def collect_changes(hives, field_name, new_value, condition) -> list:
    return [
        Preview(hive, field_name, getattr(hive, field_name), new_value)
        for hive in hives
        if matches_condition(hive, condition)
    ]


def apply_changes(hives, field_name, new_value, condition) -> int:
    updated = 0
    for hive in hives:
        if matches_condition(hive, condition):
            setattr(hive, field_name, new_value)
            updated += 1
    return updated


if __name__ == "__main__":
    sample = [
        Hive("Улей-1", "Карника", 4, date(2024, 3, 1)),
        Hive("Улей-2", "Итальянец", 3, date(2024, 3, 1)),
        Hive("Улей-3", "Карника", 2, date(2024, 3, 1)),
    ]

    preview = collect_changes(
        sample,
        "strength",
        5,
        lambda hive: hive.breed == "Карника",
    )
    print("Предварительный просмотр изменений:")
    for item in preview:
        print(
            f"  {item.hive.name}: {item.field} "
            f"{item.old_value} -> {item.new_value}"
        )

    count = apply_changes(
        sample,
        "strength",
        5,
        lambda hive: hive.breed == "Карника",
    )
    print(f"Обновлено ульев: {count}")

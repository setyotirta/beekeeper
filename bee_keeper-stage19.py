# === Stage 19: Общая сводка ===
# Project: BeeKeeper
from collections import Counter


def summarize_hives(hives):
    total = len(hives)
    by_breed = Counter(hive["breed"] for hive in hives)
    latest = sorted(hives, key=lambda hive: hive["inspection_date"], reverse=True)
    return {
        "count": total,
        "by_breed": dict(by_breed),
        "latest": latest,
    }


def summarize_breeds(hives):
    return dict(Counter(hive["breed"] for hive in hives))


def latest_inspections(hives, limit=5):
    return sorted(hives, key=lambda hive: hive["inspection_date"], reverse=True)[:limit]


def hive_report(hives):
    return {
        "count": len(hives),
        "by_breed": summarize_breeds(hives),
        "latest": latest_inspections(hives),
    }


def most_common_breeds(hives, top=3):
    breeds = Counter(hive["breed"] for hive in hives)
    return breeds.most_common(top)


def inspect_dates(hives):
    return sorted({hive["inspection_date"] for hive in hives})


def hive_names(hives):
    return [hive["name"] for hive in hives]


def hive_by_name(hives, name):
    for hive in hives:
        if hive["name"] == name:
            return hive
    return None


def strongest_hives(hives, top=3):
    return sorted(hives, key=lambda hive: hive["strength"], reverse=True)[:top]


def hive_summary(hives):
    return {
        "count": len(hives),
        "by_breed": summarize_breeds(hives),
        "latest": latest_inspections(hives),
        "strongest": strongest_hives(hives),
    }

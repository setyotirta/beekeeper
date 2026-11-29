# === Stage 12: Поиск дубликатов ===
# Project: BeeKeeper
import datetime


def normalize_str(value):
    return (
        str(value)
        .strip()
        .lower()
        .replace(" ", "")
        .replace("ё", "е")
    )


def normalize_date(value):
    text = str(value)
    for fmt in ("%d.%m.%Y", "%d.%m", "%Y-%m-%d", "%m.%d.%Y", "%m/%d/%Y"):
        try:
            return datetime.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return None


def normalize_hive(hive):
    return {
        "name": normalize_str(hive.get("name")),
        "breed": normalize_str(hive.get("breed")),
        "strength": normalize_str(hive.get("strength")),
        "inspection_date": normalize_date(hive.get("inspection_date")),
    }


def hives_are_duplicates(hive_a, hive_b):
    return normalize_hive(hive_a) == normalize_hive(hive_b)


def find_duplicate_hives(hives):
    seen = {}
    duplicates = []
    for hive in hives:
        signature = normalize_hive(hive)
        if signature in seen:
            duplicates.append((seen[signature], hive))
        else:
            seen[signature] = hive
    return duplicates

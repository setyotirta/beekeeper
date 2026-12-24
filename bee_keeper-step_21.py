# === Stage 21: Скользящее среднее ===
# Project: BeeKeeper
from statistics import mean

class Hive:
    def __init__(self, name, breed, family_strength, inspection_date):
        self.name = name
        self.breed = breed
        self.family_strength = family_strength
        self.inspection_date = inspection_date

def moving_average(hives, window=3):
    strengths = [hive.family_strength for hive in hives if isinstance(hive, Hive)]
    if len(strengths) < window:
        return []
    averages = []
    for i in range(len(strengths) - window + 1):
        chunk = strengths[i:i + window]
        averages.append(mean(chunk))
    return averages

def moving_average_by_hive(hives, window=3):
    hive_map = {}
    for hive in hives:
        if isinstance(hive, Hive):
            hive_map.setdefault(hive.name, []).append(hive.family_strength)
    results = {}
    for name, strengths in hive_map.items():
        if len(strengths) < window:
            results[name] = []
            continue
        results[name] = []
        for i in range(len(strengths) - window + 1):
            chunk = strengths[i:i + window]
            results[name].append(mean(chunk))
    return results

if __name__ == "__main__":
    sample = [
        Hive("Улей-1", "Итальянская", 5, "2024-01-15"),
        Hive("Улей-2", "Карника", 7, "2024-01-16"),
        Hive("Улей-1", "Итальянская", 6, "2024-02-15"),
        Hive("Улей-2", "Карника", 8, "2024-02-16"),
        Hive("Улей-1", "Итальянская", 6, "2024-03-15"),
        Hive("Улей-2", "Карника", 7, "2024-03-16"),
    ]
    print(moving_average(sample))
    print(moving_average_by_hive(sample))

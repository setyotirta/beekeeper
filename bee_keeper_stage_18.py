# === Stage 18: Просмотр истории ===
# Project: BeeKeeper
import json
from datetime import datetime

class Hive:
    def __init__(self, name, breed, strength, inspection_date):
        self.name = name
        self.breed = breed
        self.strength = strength
        self.inspection_date = inspection_date

    def to_compact(self):
        return {
            "name": self.name,
            "breed": self.breed,
            "strength": self.strength,
            "inspection_date": self.inspection_date,
        }

    @staticmethod
    def from_compact(data):
        return Hive(
            name=data["name"],
            breed=data["breed"],
            strength=data["strength"],
            inspection_date=data["inspection_date"],
        )

def render_compact(hive):
    return (
        f"Улей: {hive.name}\n"
        f"Порода: {hive.breed}\n"
        f"Сила семьи: {hive.strength}\n"
        f"Дата осмотра: {hive.inspection_date}"
    )

def load_hive_from_json(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return Hive.from_compact(data)

def save_hive_to_json(hive, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(hive.to_compact(), f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    hive = Hive(
        name="Солнечный",
        breed="Итальянская",
        strength=4,
        inspection_date="2024-06-15",
    )
    print(render_compact(hive))
    save_hive_to_json(hive, "hive.json")

    loaded = load_hive_from_json("hive.json")
    print(render_compact(loaded))

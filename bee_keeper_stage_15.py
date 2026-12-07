# === Stage 15: Избранное ===
# Project: BeeKeeper
import datetime


class FavoriteManager:
    """Управление избранными ульями для пасеки BeeKeeper."""

    def __init__(self):
        self._favorites = {}

    def add_favorite(self, hive):
        self._favorites[hive.name] = hive

    def remove_favorite(self, hive):
        if hive.name in self._favorites:
            del self._favorites[hive.name]

    def is_favorite(self, hive):
        return hive.name in self._favorites

    def get_favorites(self):
        return list(self._favorites.values())

    def __len__(self):
        return len(self._favorites)

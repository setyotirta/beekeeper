# === Stage 23: Серии по дням ===
# Project: BeeKeeper
from collections import OrderedDict
from datetime import date


class DaySeries:
    def __init__(self, hive_name, start, actions):
        self.hive_name = hive_name
        self.start = start
        self.actions = actions


def group_consecutive_days_by_hive(records):
    ordered = OrderedDict()
    for record in records:
        key = (record["hive"], record["date"])
        if key in ordered:
            ordered[key]["actions"].append(record["action"])
        else:
            ordered[key] = {
                "hive": record["hive"],
                "start": record["date"],
                "actions": [record["action"]],
            }
    grouped = []
    for item in ordered.values():
        item["end"] = item["start"]
        end = item["start"]
        while end < item["actions"][-1]["_date"]:
            end += timedelta(days=1)
        item["end"] = end
        grouped.append(DaySeries(item["hive"], item["start"], item["actions"]))
    return grouped


def iter_series_days(series):
    current = series.start
    while current <= series.end:
        yield current
        current += timedelta(days=1)

# === Stage 16: Статусы записей ===
# Project: BeeKeeper
"""
Этап 16: статусы жизненного цикла улья и допустимые переходы между ними.
"""

LIFE_CYCLE_STATUS = {
    "новый": {
        "label": "Новый",
        "transitions": {"осмотрен", "ликвидирован"},
    },
    "осмотрен": {
        "label": "Осмотрен",
        "transitions": {"продуктивный", "ликвидирован"},
    },
    "продуктивный": {
        "label": "Продуктивный",
        "transitions": {"подкормка", "укрепление", "ликвидирован"},
    },
    "подкормка": {
        "label": "Подкормка",
        "transitions": {"продуктивный", "укрепление", "ликвидирован"},
    },
    "укрепление": {
        "label": "Укрепление",
        "transitions": {"продуктивный", "ликвидирован"},
    },
    "ликвидирован": {
        "label": "Ликвидирован",
        "transitions": set(),
    },
}

VALID_TRANSITIONS = {
    ("новый", "осмотрен"),
    ("новый", "ликвидирован"),
    ("осмотрен", "продуктивный"),
    ("осмотрen", "ликвидирован"),
    ("продуктивный", "подкормка"),
    ("продуктивный", "укрепление"),
    ("продуктивный", "ликвидирован"),
    ("подкормка", "продуктивный"),
    ("подкормка", "укрепление"),
    ("подкормка", "ликвидирован"),
    ("укрепление", "продуктивный"),
    ("укрепление", "ликвидирован"),
}


def is_valid_transition(from_status, to_status):
    return (from_status, to_status) in VALID_TRANSITIONS


def get_status_label(status):
    return LIFE_CYCLE_STATUS.get(status, {}).get("label", status)


def get_allowed_transitions(status):
    return set(LIFE_CYCLE_STATUS.get(status, {}).get("transitions", set()))


if __name__ == "__main__":
    for status, data in LIFE_CYCLE_STATUS.items():
        print(f"{status:12} -> {data['label']:12} | переходы: {', '.join(sorted(data['transitions']))}")

# === Stage 17: Смена статуса ===
# Project: BeeKeeper
from datetime import date


ALLOWED_TRANSITIONS = {
    "новый": {"осмотрен", "сильный", "слабый", "отстрочен"},
    "осмотрен": {"новый", "сильный", "слабый"},
    "сильный": {"осмотрен", "слабый", "отстрочен"},
    "слабый": {"осмотрен", "сильный", "отстрочен"},
    "отстрочен": {"осмотрен", "сильный", "слабый", "новый"},
}


def is_valid_transition(current_status, new_status):
    if current_status not in ALLOWED_TRANSITIONS:
        return False
    return new_status in ALLOWED_TRANSITIONS[current_status]


class Hive:
    def __init__(self, name, breed, strength, inspection_date):
        self.name = name
        self.breed = breed
        self.strength = strength
        self.inspection_date = inspection_date

    @property
    def status(self):
        if self.strength >= 7:
            return "сильный"
        if self.strength <= 2:
            return "слабый"
        return "осмотрен"

    def change_status(self, new_status, reason):
        if new_status not in ALLOWED_TRANSITIONS:
            raise ValueError(
                f"Недопустимый статус: {new_status}. "
                f"Допустимые: {', '.join(ALLOWED_TRANSITIONS[self.status])}"
            )
        if not is_valid_transition(self.status, new_status):
            raise ValueError(
                f"Недопустимый переход из статуса '{self.status}' в '{new_status}'"
            )
        if not reason or not reason.strip():
            raise ValueError("Причина перехода обязательна")
        self.status = new_status
        self.inspection_date = date.today()
        return reason

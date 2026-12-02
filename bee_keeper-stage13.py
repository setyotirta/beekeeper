# === Stage 13: Слияние записей ===
# Project: BeeKeeper
import random


def merge_records(base, challenger, field_specs):
    """Объединяет две записи «улей».

    Для каждого поля из field_specs выбирается победитель:
    - 'higher'  -> победитель у записи с большим значением
    - 'lower'   -> победитель у записи с меньшим значением
    - 'name'    -> победитель по алфавиту (записи с меньшим названием)
    - 'stronger'-> победитель у записи со большей силой семьи
    """
    result = dict(base)

    for field, mode in field_specs:
        base_value = base.get(field)
        challenger_value = challenger.get(field)

        if mode == 'higher':
            winner = challenger if challenger_value > base_value else base
        elif mode == 'lower':
            winner = challenger if challenger_value < base_value else base
        elif mode == 'name':
            winner = challenger if str(challenger_value) < str(base_value) else base
        elif mode == 'stronger':
            winner = challenger if challenger.get('strength') > base.get('strength') else base
        else:
            winner = challenger

        result[field] = winner.get(field)

    return result


def merge_all_records(base, challenger, field_specs):
    """Рекурсивно объединяет записи «улей» по методу «победитель выбывает».

    На каждом шаге сравниваются две записи и победитель продолжает
    соревноваться со следующим соперником. В конце остаётся один победитель.
    """
    participants = [base, challenger]

    for next_challenger in participants[1:]:
        participants = [merge_records(participants[0], next_challenger, field_specs)]

    return participants[0]


def build_comparison_record(base, challenger, field_specs):
    """Строит запись «улей» с объединёнными полями и статистикой.

    Возвращает победителя по каждому полю, а также подсчёт побед
    каждой из исходных записей для последующего определения общего
    чемпиона среди ульев.
    """
    base_wins = 0
    challenger_wins = 0

    for field, mode in field_specs:
        base_value = base.get(field)
        challenger_value = challenger.get(field)

        if mode == 'higher':
            winner = challenger if challenger_value > base_value else base
        elif mode == 'lower':
            winner = challenger if challenger_value < base_value else base
        elif mode == 'name':
            winner = challenger if str(challenger_value) < str(base_value) else base
        elif mode == 'stronger':
            winner = challenger if challenger.get('strength') > base.get('strength') else base
        else:
            winner = challenger

        result_field = field
        result_value = winner.get(field)

        if winner is base:
            base_wins += 1
        else:
            challenger_wins += 1

    base_name = base.get('name', 'без названия')
    challenger_name = challenger.get('name', 'без названия')
    total_fields = len(field_specs)

    base_title = 'чемпион' if base_wins == total_fields else 'участник'
    challenger_title = 'участник' if base_wins != total_fields else 'участник'

    record = {
        'name': base_name,
        'breed': result_value,
        'strength': result_value,
        'inspection_date': base.get('inspection_date'),
        'base_wins': base_wins,
        'challenger_wins': challenger_wins,
        'field_specs': field_specs,
    }

    return record


def select_champion(records):
    """Определяет чемпиона среди записей «улей».

    Чемпион - запись с максимальным количеством побед по всем полям.
    При равенстве побед выбирается запись с лучшим названием.
    """
    if not records:
        return None

    best = max(records, key=lambda r: (r.get('base_wins', 0), r.get('challenger_wins', 0)))

    return best


def random_record(name, breed, strength, inspection_date):
    """Создаёт случайную запись «улей» для тестирования.

    Используется для генерации тестовых данных при разработке
    и отладке модуля объединения записей.
    """
    return {
        'name': name,
        'breed': breed,
        'strength': strength,
        'inspection_date': inspection_date,
    }

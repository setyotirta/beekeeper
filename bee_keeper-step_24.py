# === Stage 24: Сроки медосбора ===
# Project: BeeKeeper
from datetime import date, timedelta


def calculate_honey_collection_dates(breed, force, season, start_date, inspection_count):
    """
    Рассчитывает примерные сроки медосбора по сезону и силе семьи.

    breed - порода пчёл: 'carpathian', 'italian', 'caucasian', 'buckfast'
    force - сила семьи (1-5)
    season - сезон: 'spring', 'summer', 'autumn'
    start_date - дата начала медосбора
    inspection_count - количество осмотров семьи

    Возвращает список дат, когда ожидать пик медосбора.
    """
    breed_speed = {
        'carpathian': 1.8,
        'italian': 1.3,
        'caucasian': 1.5,
        'buckfast': 1.2,
    }

    season_offset = {
        'spring': 7,
        'summer': 0,
        'autumn': 14,
    }

    force_factor = 0.7 + (force / 10)

    days_to_peak = (
        season_offset.get(season, 0)
        + (14 / breed_speed.get(breed, 1.2))
        - (inspection_count * 2)
    ) * force_factor

    peak_date = start_date + timedelta(days=days_to_peak)
    return [peak_date, peak_date - timedelta(days=3), peak_date + timedelta(days=3)]


def calculate_feed_requirements(force, temperature, honey_stored, target_weight):
    """
    Рассчитывает примерные требования к подкормке.

    force - сила семьи (1-5)
    temperature - температура окружающей среды (°C)
    honey_stored - текущий запас мёда (кг)
    target_weight - целевой вес семьи (кг)

    Возвращает словарь с рекомендациями по подкормке.
    """
    if honey_stored >= target_weight:
        return {'feed_required': False, 'reason': 'Запасы достаточны'}

    deficit = target_weight - honey_stored

    if temperature < 10:
        factor = 1.5
    elif temperature < 15:
        factor = 1.2
    else:
        factor = 1.0

    feed_amount = round(deficit * factor, 1)

    if force <= 2:
        recommendation = 'С осторожностью, семья слабая'
    elif force >= 4:
        recommendation = 'Семья сильная, можно увеличить отплодовложение'
    else:
        recommendation = 'Средняя сила семьи'

    return {
        'feed_required': True,
        'amount_kg': feed_amount,
        'recommendation': recommendation,
    }

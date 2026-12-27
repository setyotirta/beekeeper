# === Stage 22: Аномальные значения ===
# Project: BeeKeeper
from statistics import mean, stdev


def detect_anomalies(values, threshold_multiplier=2.0, min_samples=4):
    """
    Выявляет аномальные значения числового поля улья простым
    статистическим методом: отклонение более чем в threshold_multiplier
    раз от среднего по сравнению со стандартным отклонением.
    """
    if not values:
        return []

    mean_value = mean(values)
    std_value = stdev(values)

    if std_value == 0:
        return []

    anomalies = []
    for value in values:
        if abs(value - mean_value) > threshold_multiplier * std_value:
            anomalies.append(value)

    return anomalies


if __name__ == "__main__":
    sample_values = [5, 6, 5, 7, 6, 20]
    detected = detect_anomalies(sample_values)
    print("Аномальные значения:", detected)

# === Stage 20: Месячный отчёт ===
# Project: BeeKeeper
import calendar
from datetime import datetime, timedelta


def format_month_header(year, month):
    return f"{calendar.month_name[month]} {year}"


def sum_values(records):
    return sum(float(r.get("value", 0)) for r in records)


def average_value(records):
    total = sum_values(records)
    return round(total / len(records), 1) if records else 0.0


def build_month_report(records, month_start, month_end, prev_month_start, prev_month_end):
    current_records = [r for r in records if month_start <= r["date"] <= month_end]
    previous_records = [r for r in records if prev_month_start <= r["date"] <= prev_month_end]

    current_count = len(current_records)
    previous_count = len(previous_records)
    current_total = sum_values(current_records)
    previous_total = sum_values(previous_records)
    current_average = average_value(current_records)
    previous_average = average_value(previous_records)

    if previous_count:
        count_delta = current_count - previous_count
        total_delta = round(current_total - previous_total, 1)
        total_pct = round((total_delta / previous_total * 100), 1) if previous_total else 0.0
        average_delta = round(current_average - previous_average, 1)
        average_pct = round((average_delta / previous_average * 100), 1) if previous_average else 0.0
    else:
        count_delta = current_count
        total_delta = round(current_total, 1)
        total_pct = 0.0
        average_delta = current_average
        average_pct = 0.0

    report = {
        "month_start": month_start,
        "month_end": month_end,
        "current_count": current_count,
        "current_total": current_total,
        "current_average": current_average,
        "previous_count": previous_count,
        "previous_total": previous_total,
        "previous_average": previous_average,
        "count_delta": count_delta,
        "count_pct": round((count_delta / previous_count * 100), 1) if previous_count else 0.0,
        "total_delta": total_delta,
        "total_pct": total_pct,
        "average_delta": average_delta,
        "average_pct": average_pct,
    }
    return report


def render_month_report(report):
    lines = [format_month_header(report["month_start"].year, report["month_start"].month)]
    lines.append(f"Осмотровов: {report['current_count']}")
    lines.append(f"Сумма: {report['current_total']}")
    lines.append(f"Среднее: {report['current_average']}")
    lines.append("")
    lines.append(f"Прошлый месяц:")
    lines.append(f"Осмотровов: {report['previous_count']}")
    lines.append(f"Сумма: {report['previous_total']}")
    lines.append(f"Среднее: {report['previous_average']}")
    lines.append("")
    lines.append(f"Изменение осмотровов: {report['count_delta']} ({report['count_pct']}%)")
    lines.append(f"Изменение суммы: {report['total_delta']} ({report['total_pct']}%)")
    lines.append(f"Изменение среднего: {report['average_delta']} ({report['average_pct']}%)")
    return "\n".join(lines)


def get_month_range(year, month):
    start = datetime(year, month, 1)
    end = start.replace(day=calendar.monthrange(year, month)[1])
    return start, end


def get_previous_month_range(year, month):
    if month == 1:
        prev_year, prev_month = year - 1, 12
    else:
        prev_year, prev_month = year, month - 1
    return get_month_range(prev_year, prev_month)


def build_monthly_report(records, year, month):
    month_start, month_end = get_month_range(year, month)
    prev_month_start, prev_month_end = get_previous_month_range(year, month)
    report = build_month_report(records, month_start, month_end, prev_month_start, prev_month_end)
    return report, render_month_report(report)

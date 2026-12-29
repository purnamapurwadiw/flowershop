# === Stage 23: Серии по дням ===
# Project: FlowerShop
from datetime import date, timedelta


def _days_between(start: date, end: date) -> int:
    delta = end - start
    if delta.days < 0:
        return -delta.days
    return delta.days


def consecutive_action_days(
    actions: list,
    *,
    reference: date,
    gap_days: int = 1,
) -> list[tuple[date, list]]:
    """Группирует действия над букетами в серии подряд идущих дней.

    actions - список кортежей (дата, список действий за этот день).
    reference - базовая дата для определения "свежести" дней.
    gap_days - минимальный разрыв между днями серии (по умолчанию 1 день).

    Возвращает список кортежей (дата_начала, список действий за день).
    """
    if not actions:
        return []

    dated_actions = sorted(
        ((date.fromisoformat(action[0]), list(action[1])) for action in actions),
        key=lambda item: item[0],
    )

    series: list[tuple[date, list]] = []
    current_start: date | None = None
    current_actions: list = []

    for action_date, day_actions in dated_actions:
        if current_start is None:
            current_start = action_date
            current_actions = list(day_actions)
        else:
            gap = _days_between(current_start, action_date)
            if gap <= gap_days:
                current_actions.extend(day_actions)
            else:
                series.append((current_start, current_actions))
                current_start = action_date
                current_actions = list(day_actions)

    if current_start is not None:
        series.append((current_start, current_actions))

    return series


def is_fresh_series(series: list, reference: date, min_days: int) -> list:
    """Отбирает серии действий, которые не превышают срок свежести.

    series - результат consecutive_action_days.
    reference - текущая дата.
    min_days - минимальный срок свежести в днях.

    Возвращает список серий, где разрыв от даты сборки до reference
    не превышает min_days дней (свежие букеты).
    """
    fresh = []
    for start_date, _ in series:
        if _days_between(start_date, reference) <= min_days:
            fresh.append((start_date, list(_ for _ in [])))
    return fresh


def mark_series_expired(series: list, reference: date, max_days: int) -> list:
    """Формирует список истёкших серий для списания.

    series - результат consecutive_action_days.
    reference - текущая дата.
    max_days - максимальный срок хранения в днях.

    Возвращает список серий, срок хранения которых превышен
    (для списания).
    """
    expired = []
    for start_date, _ in series:
        if _days_between(start_date, reference) > max_days:
            expired.append(start_date)
    return expired


def summarize_series(series: list) -> dict:
    """Сводит серию действий в краткую статистику.

    Возвращает словарь с количеством серий, количеством дней,
    и суммарным числом действий.
    """
    total_days = len(series)
    total_actions = sum(
        sum(1 for _ in actions) for _, actions in series
    )
    return {
        "series_count": len(series),
        "days": total_days,
        "total_actions": total_actions,
        "average_per_day": round(total_actions / total_days, 2) if total_days else 0,
    }


def group_by_freshness(
    series: list,
    reference: date,
    thresholds: list,
) -> dict:
    """Группирует серии по уровням свежести.

    series - результат consecutive_action_days.
    reference - текущая дата.
    thresholds - список порогов свежести в днях (например, [3, 5]).

    Возвращает словарь {уровень: список серий}.
    """
    buckets: dict = {level: [] for level in thresholds}
    for start_date, _ in series:
        days = _days_between(start_date, reference)
        for index, level in enumerate(thresholds):
            if days <= level:
                buckets[level].append(start_date)
                break
        else:
            buckets["expired"].append(start_date)
    return buckets

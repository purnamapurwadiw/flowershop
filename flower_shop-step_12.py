# === Stage 12: Быстрые фильтры ===
# Project: FlowerShop
from datetime import datetime, date


def _today():
    return date.today()


def _this_week():
    today = _today()
    monday = today - date.weekday()
    return date(monday.year, monday.month, monday.day), today


def is_fresh_today(bouquet):
    try:
        assembled = datetime.fromisoformat(bouquet["assembled_at"]).date()
    except (KeyError, ValueError):
        return False
    return assembled == _today()


def is_fresh_this_week(bouquet):
    try:
        assembled = datetime.fromisoformat(bouquet["assembled_at"]).date()
    except (KeyError, ValueError):
        return False
    start, end = _this_week()
    return start <= assembled <= end


def is_expired(bouquet):
    try:
        assembled = datetime.fromisoformat(bouquet["assembled_at"]).date()
    except (KeyError, ValueError):
        return False
    return assembled < _today()


def filter_bouquets(by, bouquets):
    if by == "today":
        return [b for b in bouquets if is_fresh_today(b)]
    if by == "this_week":
        return [b for b in bouquets if is_fresh_this_week(b)]
    if by == "expired":
        return [b for b in bouquets if is_expired(b)]
    return []


if __name__ == "__main__":
    sample = [
        {"name": "Ромашки", "assembled_at": "2026-08-10"},
        {"name": "Розы", "assembled_at": "2026-08-11"},
        {"name": "Тюльпаны", "assembled_at": "2026-07-01"},
    ]
    for label, key in (("сегодня", "today"), ("на этой неделе", "this_week"), ("просроченные", "expired")):
        print(label, "->", [b["name"] for b in filter_bouquets(key, sample)])

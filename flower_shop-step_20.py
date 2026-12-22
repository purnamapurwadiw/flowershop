# === Stage 20: Свежесть цветов ===
# Project: FlowerShop
from datetime import date

# Этап 20 из 57: оценка свежести цветов по дате поставки и типу.

# Карта типов цветов: (минимальные поставки жизнеспособности в днях,
# порог "свежий", порог "под сушку").
FRESHNESS_PROFILE = {
    "roses":   (7, 14, 21),
    "tulips":  (5, 10, 15),
    "lilies":  (6, 12, 18),
    "orchids": (10, 20, 30),
    "sunflowers": (4, 8, 12),
    "hydrangeas": (9, 15, 22),
}

DEFAULT_PROFILE = (7, 14, 21)


def freshness_level(delivery_date, flower_type, delivery_today=None):
    """Возвращает строку уровня свежести цветка.

    delivery_date: дата поставки (datetime.date или datetime).
    flower_type:   ключ из FRESHNESS_PROFILE.
    delivery_today: сегодняшняя дата; по умолчанию берётся из системы.
    """
    if delivery_date is None:
        return "unknown"
    today = delivery_today or date.today()
    age_days = (today - delivery_date).days
    if age_days < 0:
        return "future_delivery"
    minimum, fresh_limit, drying_limit = FRESHNESS_PROFILE.get(
        flower_type, DEFAULT_PROFILE
    )
    if age_days <= minimum:
        return "fresh"
    if age_days <= fresh_limit:
        return "ok"
    if age_days <= drying_limit:
        return "wilting"
    return "expired"


def freshness_score(delivery_date, flower_type, delivery_today=None):
    """Числовой балл свежести (100 -> 0).

    100 — только что поставлен, 0 — просрочен.
    """
    level = freshness_level(delivery_date, flower_type, delivery_today)
    if level == "fresh":
        return 100
    if level == "ok":
        return 70
    if level == "wilting":
        return 35
    if level == "expired":
        return 0
    return 50


def should_write_off(delivery_date, flower_type, delivery_today=None):
    """Флаг: нужно ли списать цветок (просрочен)."""
    return freshness_level(delivery_date, flower_type, delivery_today) == "expired"

# === Stage 18: Недельный отчёт ===
# Project: FlowerShop
from datetime import date, timedelta

DAY_NAMES = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]


def _weekday(d: date) -> str:
    return DAY_NAMES[d.weekday()]


def _fmt_date(d: date) -> str:
    return d.strftime("%d.%m.%Y")


def _fmt_money(value) -> str:
    return f"{value:,.2f}"


def render_week_report(week_start: date, bouquets, flowers):
    lines = []
    lines.append("=" * 60)
    lines.append("  НЕДЕЛЬНЫЙ ОТЧЁТ ЦВЕТОЧНОЙ ЛАВКИ")
    lines.append("=" * 60)
    lines.append(f"Неделя: {_fmt_date(week_start)} — {_fmt_date(week_start + timedelta(days=6))}")
    lines.append("")

    lines.append("-" * 60)
    lines.append("  БУКЕТЫ")
    lines.append("-" * 60)
    bouquet_rows = []
    for b in bouquets:
        if week_start <= b.assembled_on < week_start + timedelta(days=7):
            bouquet_rows.append((b.name, b.composition, b.price, b.assembled_on))
    if not bouquet_rows:
        lines.append("  (нет данных)")
    else:
        lines.append(f"  {'Название':<24} {'Состав':<20} {'Цена':>10} {'Собр.':>10}")
        lines.append("  " + "-" * 50)
        for name, composition, price, assembled_on in bouquet_rows:
            lines.append(
                f"  {name:<24} {composition:<20} {_fmt_money(price):>10} {_fmt_date(assembled_on):>10}"
            )
    lines.append("")

    lines.append("-" * 60)
    lines.append("  ЦВЕТОКИ")
    lines.append("-" * 60)
    flower_rows = []
    for f in flowers:
        flower_rows.append((f.name, f.species, f.count, f.price_per_unit))
    if not flower_rows:
        lines.append("  (нет данных)")
    else:
        lines.append(f"  {'Название':<24} {'Вид':<20} {'Кол-во':>8} {'Цена/ед':>10}")
        lines.append("  " + "-" * 50)
        for name, species, count, price_per_unit in flower_rows:
            lines.append(
                f"  {name:<24} {species:<20} {count:>8} {_fmt_money(price_per_unit):>10}"
            )
    lines.append("")
    lines.append("=" * 60)
    return "\n".join(lines)

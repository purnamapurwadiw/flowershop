# === Stage 19: Месячный отчёт ===
# Project: FlowerShop
# flower_report.py

from datetime import datetime


def format_currency(value):
    return f"{value:,.2f} ₽"


def parse_date(value):
    if isinstance(value, datetime):
        return value
    return datetime.strptime(value, "%Y-%m-%d")


def get_month_key(date):
    return (date.year, date.month)


def summarize_bouquets(bouquets, month):
    total_revenue = 0
    sold_count = 0
    for bouquet in bouquets:
        if get_month_key(bouquet["assembled_at"]) == month:
            total_revenue += bouquet["price"]
            sold_count += 1
    return total_revenue, sold_count


def summarize_supplies(supplies, month):
    total_cost = 0
    total_qty = 0
    for supply in supplies:
        if get_month_key(parse_date(supply["arrival_date"])) == month:
            total_cost += supply["cost"]
            total_qty += supply["quantity"]
    return total_cost, total_qty


def summarize_wastage(wastages, month):
    total_wastage = 0
    for waste in wastages:
        if get_month_key(parse_date(waste["date"])) == month:
            total_wastage += waste["amount"]
    return total_wastage


def build_month_report(current_month, previous_month, bouquets, supplies, wastages):
    current_revenue, current_sold = summarize_bouquets(bouquets, current_month)
    previous_revenue, previous_sold = summarize_bouquets(bouquets, previous_month)

    current_cost, current_qty = summarize_supplies(supplies, current_month)
    previous_cost, previous_qty = summarize_supplies(supplies, previous_month)

    current_wastage = summarize_wastage(wastages, current_month)
    previous_wastage = summarize_wastage(wastages, previous_month)

    revenue_delta = current_revenue - previous_revenue
    sold_delta = current_sold - previous_sold
    cost_delta = current_cost - previous_cost
    qty_delta = current_qty - previous_qty
    wastage_delta = current_wastage - previous_wastage

    return {
        "current_month": current_month,
        "previous_month": previous_month,
        "revenue": current_revenue,
        "revenue_previous": previous_revenue,
        "revenue_delta": revenue_delta,
        "sold": current_sold,
        "sold_previous": previous_sold,
        "sold_delta": sold_delta,
        "cost": current_cost,
        "cost_previous": previous_cost,
        "cost_delta": cost_delta,
        "qty": current_qty,
        "qty_previous": previous_qty,
        "qty_delta": qty_delta,
        "wastage": current_wastage,
        "wastage_previous": previous_wastage,
        "wastage_delta": wastage_delta,
        "avg_price": current_revenue / current_sold if current_sold else 0,
        "margin": (current_revenue - current_cost) / current_revenue if current_revenue else 0,
    }


def format_report(report):
    lines = [
        f"Отчёт за {report['current_month'][0]}-{report['current_month'][1]:02d}",
        f"Прошлый месяц: {report['previous_month'][0]}-{report['previous_month'][1]:02d}",
        "",
        f"Выручка: {format_currency(report['revenue'])}",
        f"  (был: {format_currency(report['revenue_previous'])}, "
        f"изм: {'+' if report['revenue_delta'] >= 0 else ''}{format_currency(report['revenue_delta'])})",
        f"Продано букетов: {report['sold']} "
        f"(было: {report['sold_previous']}, изм: {report['sold_delta']:+d})",
        f"Средний чек: {format_currency(report['avg_price'])}",
        f"Маржа: {report['margin'] * 100:.1f}%",
        "",
        f"Затраты на поставки: {format_currency(report['cost'])}",
        f"  (было: {format_currency(report['cost_previous'])}, "
        f"изм: {'+' if report['cost_delta'] >= 0 else ''}{format_currency(report['cost_delta'])})",
        f"Поставлено цветов: {report['qty']} "
        f"(было: {report['qty_previous']}, изм: {report['qty_delta']:+d})",
        "",
        f"Списания: {format_currency(report['wastage'])}",
        f"  (было: {format_currency(report['wastage_previous'])}, "
        f"изм: {'+' if report['wastage_delta'] >= 0 else ''}{format_currency(report['wastage_delta'])})",
    ]
    return "\n".join(lines)

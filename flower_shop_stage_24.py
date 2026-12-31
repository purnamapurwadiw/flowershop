# === Stage 24: Топ записей ===
# Project: FlowerShop
from datetime import date


def top_n_bouquets(bouquets, key, n=3):
    """
    Возвращает топ-N букетов по указанному показателю.

    bouquets - список словарей (записей) с букетами.
    key - ключ записи, по которому сортируем.
    n - количество записей в результате.
    """
    return sorted(bouquets, key=lambda b: b.get(key), reverse=True)[:n]


if __name__ == "__main__":
    data = [
        {"name": "Ромашки", "price": 1200, "assembled": date(2024, 1, 1)},
        {"name": "Розы", "price": 2500, "assembled": date(2024, 1, 2)},
        {"name": "Тюльпаны", "price": 1800, "assembled": date(2024, 1, 3)},
    ]
    for bouquet in top_n_bouquets(data, "price", 2):
        print(bouquet)

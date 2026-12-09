# === Stage 16: Просмотр истории ===
# Project: FlowerShop
import datetime


class Bouquet:
    def __init__(self, name, composition, price, assembly_date):
        self.name = name
        self.composition = composition
        self.price = price
        self.assembly_date = assembly_date

    def to_compact(self):
        return f"#{id(self):06d} {self.name!r} {self.composition} {self.price} руб. собран: {self.assembly_date}"


def print_bouquet_history(bouquet):
    record = bouquet.to_compact()
    print(record)
    print(f"  история записи «букет»:")
    print(f"  имя      : {bouquet.name}")
    print(f"  состав   : {', '.join(bouquet.composition)}")
    print(f"  цена     : {bouquet.price} руб.")
    print(f"  дата сборки: {bouquet.assembly_date}")
    print(f"  длина    : {len(record)} символов")


if __name__ == "__main__":
    example = Bouquet("Ромашки", ["ромашка", "эвкалипт"], 1200, datetime.date(2024, 5, 14))
    print_bouquet_history(example)

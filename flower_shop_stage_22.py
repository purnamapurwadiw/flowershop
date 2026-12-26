# === Stage 22: Аномальные значения ===
# Project: FlowerShop
from statistics import mean, pstdev


class OutlierDetector:
    def __init__(self, field_name):
        self.field_name = field_name

    def _extract_values(self, rows):
        values = [row[self.field_name] for row in rows if self.field_name in row]
        return values

    def detect(self, rows):
        values = self._extract_values(rows)
        if not values:
            return []
        if len(values) < 3:
            return []
        count = len(values)
        average = mean(values)
        standard_deviation = pstdev(values)
        if standard_deviation == 0:
            return []
        lower_bound = average - 2 * standard_deviation
        upper_bound = average + 2 * standard_deviation
        outliers = []
        for row in rows:
            value = row[self.field_name]
            if value < lower_bound or value > upper_bound:
                outliers.append(row)
        return outliers


def find_price_anomalies(rows):
    detector = OutlierDetector("price")
    return detector.detect(rows)


def find_date_anomalies(rows):
    detector = OutlierDetector("assembly_date")
    return detector.detect(rows)


def analyze_field(rows, field_name):
    detector = OutlierDetector(field_name)
    return detector.detect(rows)

# === Stage 21: Скользящее среднее ===
# Project: FlowerShop
from collections import deque


def moving_average(values, window):
    """
    Вычисляет скользящее среднее по числовому показателю.

    values: итерируемый объект с числовыми значениями.
    window: размер скользящего окна (>= 1).

    Возвращает список средних значений; для каждого элемента списка
    результат учитывает не более `window` последних значений.
    """
    if window < 1:
        raise ValueError("Размер окна должен быть не менее 1")

    window = max(window, 1)
    queue = deque(maxlen=window)
    result = []

    for value in values:
        queue.append(value)
        result.append(sum(queue) / len(queue))

    return result


def moving_average_by_bouquet(bouquets, value_selector):
    """
    Вычисляет скользящее среднее показателя для каждого букета.

    bouquets: последовательность объектов «букет».
    value_selector: функция, принимающая букет и возвращающая число.

    Возвращает словарь вида {id: [средние значения]}.
    """
    averages = {}

    for bouquet in bouquets:
        series = [value_selector(bouquet) for bouquet in bouquets]
        averages[id(bouquet)] = moving_average(series, value_selector.__defaults__[0] if hasattr(value_selector, '__defaults__') else 3)

    return averages


def moving_average_by_bouquet_fixed(bouquets, window=3, value_selector=None):
    """
    Вычисляет скользящее среднее показателя для каждого букета.

    bouquets: последовательность объектов «букет».
    window: размер скользящего окна.
    value_selector: функция, принимающая букет и возвращающая число.
                 По умолчанию используется дата сборки (в днях с начала эпохи).

    Возвращает словарь вида {id: [средние значения]}.
    """
    if value_selector is None:
        from datetime import datetime

        epoch = datetime(2000, 1, 1)

        def default_selector(bouquet):
            days = (bouquet.assembled_at - epoch).days
            return days if days >= 0 else 0

        value_selector = default_selector

    averages = {}

    for bouquet in bouquets:
        series = [value_selector(bouquet) for bouquet in bouquets]
        averages[id(bouquet)] = moving_average(series, window)

    return averages


if __name__ == "__main__":
    sample = [1, 2, 3, 4, 5]
    print("Скользящее среднее:", moving_average(sample, 3))

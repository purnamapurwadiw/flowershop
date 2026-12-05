# === Stage 14: Смена статуса ===
# Project: FlowerShop
status_transitions = {
    "new": {"available": ["packed"], "reason": "Переход в статус «упакован»"},
    "packed": {"available": ["ready", "returned_to_supplier"], "reason": "Переход из «упакованного»"},
    "ready": {"available": ["sold", "returned_to_supplier"], "reason": "Переход из «готового»"},
    "returned_to_supplier": {"available": ["new"], "reason": "Возврат поставщику для повторной сдачи"},
    "sold": {"available": [], "reason": "Проданный букет не может менять статус"},
}

class BouquetStatusError(Exception):
    """Исключение для недопустимых переходов статуса букета."""
    def __init__(self, bouquet_name, current_status, target_status):
        self.bouquet_name = bouquet_name
        self.current_status = current_status
        self.target_status = target_status
        allowed = status_transitions.get(current_status, {}).get("available", [])
        message = (
            f"Недопустимый переход для букета «{bouquet_name}» из статуса «{current_status}» "
            f"в статус «{target_status}». Допустимые переходы: {', '.join(allowed) if allowed else 'нет'}."
        )
        super().__init__(message)


class Bouquet:
    def __init__(self, name, composition, price, assembly_date):
        self.name = name
        self.composition = composition
        self.price = price
        self.assembly_date = assembly_date
        self.status = "new"

    def change_status(self, target_status, reason=None):
        if target_status not in status_transitions:
            raise BouquetStatusError(self.name, self.status, target_status)
        if target_status not in status_transitions[self.status]["available"]:
            raise BouquetStatusError(self.name, self.status, target_status)
        self.status = target_status
        self.status_change_reason = reason or status_transitions[self.status]["reason"]
        return self.status, self.status_change_reason


bouquet = Bouquet("Весенний", ["роза", "тюльпан"], 2500, "2024-06-01")
print(bouquet.change_status("packed"))
print(bouquet.change_status("ready", reason="Клиент выбрал быстрее"))
print(bouquet.status, bouquet.status_change_reason)

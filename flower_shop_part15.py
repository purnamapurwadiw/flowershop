# === Stage 15: История изменений ===
# Project: FlowerShop
import datetime


class BouquetChange:
    def __init__(self, change_type, field_name, old_value, new_value):
        self.change_type = change_type
        self.field_name = field_name
        self.old_value = old_value
        self.new_value = new_value

    def get_info(self):
        return f"Изменено поле '{self.field_name}': {self.old_value} -> {self.new_value}"


class BouquetHistory:
    def __init__(self):
        self.changes = []

    def add_change(self, bouquet_id, change_type, field_name, old_value, new_value):
        self.changes.append(
            BouquetChange(change_type, field_name, old_value, new_value))

    def record_add(self, bouquet_id, field_name, new_value):
        self.add_change(bouquet_id, "add", field_name, None, new_value)

    def record_update(self, bouquet_id, field_name, old_value, new_value):
        self.add_change(bouquet_id, "update", field_name, old_value, new_value)

    def record_delete(self, bouquet_id, field_name, old_value):
        self.add_change(bouquet_id, "delete", field_name, old_value, None)

    def get_history(self, bouquet_id):
        return [
            change for change in self.changes if change.change_type != "add"
            or change.field_name == "id"
            or change.old_value is None
        ] if bouquet_id else self.changes

    def get_changes_today(self, bouquet_id):
        today = datetime.datetime.now().date()
        return [
            change for change in self.get_history(bouquet_id)
            if change.field_name == "assembled_date"
            and change.new_value and change.new_value.date() == today
        ]

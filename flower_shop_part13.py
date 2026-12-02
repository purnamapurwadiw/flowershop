# === Stage 13: Поиск дубликатов ===
# Project: FlowerShop
import re
from collections import defaultdict


def normalize_text(value):
    if value is None:
        return ""
    text = str(value).strip()
    text = re.sub(r"[^a-zа-яё]", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"\s+", " ", text)
    return text.lower()


def normalize_datetime(value):
    if value is None:
        return ""
    if isinstance(value, (int, float)):
        return str(value).zfill(14)
    text = str(value).strip()
    text = re.sub(r"[^0-9]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text


def normalize_price(value):
    if value is None:
        return ""
    return str(value).strip()


def bouquet_signature(bouquet):
    parts = []
    for field in ("title", "composition", "price", "assembly_date"):
        attribute = getattr(bouquet, field, None)
        if attribute is None:
            continue
        if field == "title":
            parts.append(normalize_text(attribute))
        elif field == "composition":
            parts.append(normalize_text(attribute))
            parts.append(normalize_text(attribute))
        elif field == "price":
            parts.append(normalize_price(attribute))
        elif field == "assembly_date":
            parts.append(normalize_datetime(attribute))
    return tuple(parts)


def find_duplicate_bouquets(bouquets):
    groups = defaultdict(list)
    for bouquet in bouquets:
        groups[bouquet_signature(bouquet)].append(bouquet)
    duplicates = []
    for candidates in groups.values():
        if len(candidates) > 1:
            duplicates.extend(candidates)
    return duplicates


def find_duplicate_bouquet_pairs(bouquets):
    seen_signatures = {}
    pairs = []
    for bouquet in bouquets:
        signature = bouquet_signature(bouquet)
        existing = seen_signatures.get(signature)
        if existing:
            for reference in existing:
                if reference is not bouquet:
                    pairs.append((reference, bouquet))
        seen_signatures.setdefault(signature, []).append(bouquet)
    return pairs

# === Stage 17: Общая сводка ===
# Project: FlowerShop
import statistics


def summarize_bouquets(bouquets):
    if not bouquets:
        return {
            "total": 0,
            "by_composition": {},
            "freshness": None,
        }

    by_composition = {}
    fresh_dates = []

    for bouquet in bouquets:
        composition = bouquet.get("composition")
        by_composition[composition] = by_composition.get(composition, 0) + 1
        date = bouquet.get("assembled_on")
        if date:
            fresh_dates.append(date)

    result = {
        "total": len(bouquets),
        "by_composition": dict(sorted(by_composition.items(), key=lambda kv: kv[1], reverse=True)),
        "freshness": {
            "newest": max(fresh_dates) if fresh_dates else None,
            "oldest": min(fresh_dates) if fresh_dates else None,
            "average_age_days": statistics.mean(fresh_dates) if fresh_dates else None,
        },
    }
    return result


def top_fresh_bouquets(bouquets, limit=5):
    dated = [b for b in bouquets if b.get("assembled_on")]
    dated.sort(key=lambda b: b.get("assembled_on"), reverse=True)
    return dated[:limit]


if __name__ == "__main__":
    sample = [
        {
            "name": "Весенний",
            "composition": "roses,tulips",
            "price": 2500,
            "assembled_on": "2025-01-10",
        },
        {
            "name": "Романтичный",
            "composition": "roses",
            "price": 3200,
            "assembled_on": "2025-01-12",
        },
        {
            "name": "Полевой",
            "composition": "tulips,daisies",
            "price": 1800,
            "assembled_on": "2025-01-11",
        },
    ]

    summary = summarize_bouquets(sample)
    print(summary)
    print(top_fresh_bouquets(sample, 2))

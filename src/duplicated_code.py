def summarize_items(items):
    count = len(items)
    total = sum(items)
    return {
        "count": count,
        "total": total,
        "average": total / max(1, count),
    }


def summarize_sales(sales):
    return summarize_items(sales)


def summarize_purchases(purchases):
    return summarize_items(purchases)

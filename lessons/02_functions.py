def calculate_roas(spend, revenue):
    if spend == 0:
        return None
    return revenue/spend

def calculate_profit(spend, revenue):
    profit = revenue-spend
    return profit

def get_status(roas):
    if roas is None:
        return "no spend"
    elif roas >=3:
        return "good"
    else:
        return "review"

campaigns = [
    {"channel": "search", "spend": 1000, "revenue": 4000},
    {"channel": "social", "spend": 500, "revenue": 750},
    {"channel": "email", "spend": 0, "revenue": 300},
    {"channel": "affiliate", "spend":200, "revenue": 900},
]
for row in campaigns:
    roas = calculate_roas(row["spend"], row["revenue"])
    profit = calculate_profit(row["spend"], row["revenue"])
    print(row["channel"], roas, profit)
    print(get_status(roas))




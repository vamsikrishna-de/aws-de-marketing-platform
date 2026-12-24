import csv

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

with open("data/campaigns.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        spend = int(row["spend"])
        revenue = int(row["revenue"])
        roas = calculate_roas(spend, revenue)
        profit = calculate_profit(spend, revenue)
        status = get_status(roas)
        print(row["channel"], roas, profit, status)
        
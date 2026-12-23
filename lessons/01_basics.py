campaigns = [
    {"channel": "search", "spend": 1000, "revenue": 4000},
    {"channel": "social", "spend":500, "revenue": 750},
    {"channel": "email", "spend":0, "revenue": 300},
    {"channel": 'affiliate', "spend":200, "revenue": 900},
]


for row in campaigns:
    if row["spend"] == 0:
        print (row["channel"], "no spend, ROAS not defined")
    else:
        roas = row["revenue"] / row["spend"]
        print(row["channel"], roas)
total_spend = 0        
for row in campaigns:
    profit = row["revenue"] - row["spend"]
    total_spend = total_spend + row["spend"]
    print(row["channel"], profit)
print("total spend", total_spend)
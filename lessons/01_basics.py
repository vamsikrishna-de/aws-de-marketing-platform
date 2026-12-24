campaigns = [
    {"channel": "search", "spend": 1000, "revenue": 4000},
    {"channel": "social", "spend":500, "revenue": 750},
    {"channel": "email", "spend":0, "revenue": 300},
    {"channel": 'affiliate', "spend":200, "revenue": 900},
]

#calculate individual rows
for row in campaigns:
    if row["spend"] == 0:
        print (row["channel"], "no spend, ROAS not defined")
    else:
        roas = row["revenue"] / row["spend"]
        print(row["channel"], roas)
#calc profit, total spend and total revenue        
total_spend = 0
total_revenue = 0     
for row in campaigns:
    profit = row["revenue"] - row["spend"]
    total_spend = total_spend + row["spend"]
    total_revenue = total_revenue + row["revenue"]
    print(row["channel"], profit)
print("total spend", total_spend)
print("total revenue", total_revenue)
print("overall ROAS", total_revenue / total_spend)
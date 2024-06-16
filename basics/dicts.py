stock = {"flour": 12, "yeast": 4, "salt": 8}

stock["butter"] = 3
stock["flour"] += 2

print("keys", list(stock.keys()))
print("items", list(stock.items()))
print("yeast", stock.get("yeast"))
print("sugar", stock.get("sugar", 0))

low = {name: qty for name, qty in stock.items() if qty < 5}
print("low stock", low)

by_qty = dict(sorted(stock.items(), key=lambda item: item[1]))
print("sorted by qty", by_qty)

import pandas as pd

def clean(name):
    return name.lower().replace(" ", "")  # ignore capitals and spaces

prices = pd.read_csv("prices.csv")
quote = pd.read_csv("quote.csv")
rates = {clean(item): rate for item, rate in zip(prices["item"], prices["rate"])}

for row in quote.itertuples():
    key = clean(row.item)

    if key not in rates:
        print(f"{row.item}: not in price list")
    elif row.rate != rates[key]:
        print(f"{row.item}: quoted {row.rate}, list price {rates[key]}")

    if row.qty * row.rate != row.amount:
        print(f"{row.item}: total should be {row.qty * row.rate}")
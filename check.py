import difflib
import re
import pandas as pd

def clean(name):
    return name.lower().replace(" ", "")  # ignore capitals and spaces

prices = pd.read_csv("prices.csv")
quote = pd.read_csv("quote.csv")
rates = {clean(item): rate for item, rate in zip(prices["item"], prices["rate"])}

for row in quote.itertuples():
    key = clean(row.item)

    if key not in rates:
        # only suggest items with the same numbers, so 12mm never matches 18mm
        same_size = [k for k in rates if re.findall(r"\d+", k) == re.findall(r"\d+", key)]
        match = difflib.get_close_matches(key, same_size, n=1, cutoff=0.8)
        if match:
            print(f"{row.item}: not found, did you mean {match[0]}?")
        else:
            print(f"{row.item}: not in price list")
    elif row.rate != rates[key]:
        print(f"{row.item}: quoted {row.rate}, list price {rates[key]}")

    if row.qty * row.rate != row.amount:
        print(f"{row.item}: total should be {row.qty * row.rate}")
import pandas as pd

prices = pd.read_csv("prices.csv")
quote = pd.read_csv("quote.csv")
rates = dict(zip(prices["item"], prices["rate"]))  # item -> correct rate

for row in quote.itertuples():
    # check 1 and 2: unknown item or wrong rate
    if row.item not in rates:
        print(f"{row.item}: not in price list")
    elif row.rate != rates[row.item]:
        print(f"{row.item}: quoted {row.rate}, list price {rates[row.item]}")

    # check 3: wrong total
    if row.qty * row.rate != row.amount:
        print(f"{row.item}: total should be {row.qty * row.rate}")
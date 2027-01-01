import difflib
import re
import pandas as pd
import streamlit as st

def clean(name):
    return name.lower().replace(" ", "")

st.set_page_config(page_title="QuoteGuard: Free Quotation Checker")
st.title("QuoteGuard: Free Quotation Checker")
st.write("Check quotations for wrong rates, wrong totals and unknown items.")

prices = pd.read_csv("prices.csv").dropna(subset=["item"])
rates = {clean(i): r for i, r in zip(prices["item"], prices["rate"])}

file = st.file_uploader("Upload a quotation CSV", type="csv")

if file:
    quote = pd.read_csv(file).dropna(subset=["item"])
    st.dataframe(quote)
    problems = []

    for row in quote.itertuples():
        key = clean(row.item)
        if key not in rates:
            same_size = [k for k in rates if re.findall(r"\d+", k) == re.findall(r"\d+", key)]
            match = difflib.get_close_matches(key, same_size, n=1, cutoff=0.8)
            if match:
                problems.append(f"{row.item}: not found, did you mean {match[0]}?")
            else:
                problems.append(f"{row.item}: not in price list")
        elif row.rate != rates[key]:
            problems.append(f"{row.item}: quoted {row.rate}, list price {rates[key]}")

        if row.qty * row.rate != row.amount:
            problems.append(f"{row.item}: total should be {row.qty * row.rate}")

    for problem in problems:
        st.warning(problem)
    if not problems:
        st.success("No problems found")

st.divider()
st.caption("Built by Patel ji")
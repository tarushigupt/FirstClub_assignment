import pandas as pd
from rapidfuzz import fuzz

def normalize(text):
    return text.lower().replace(" ", "")

def match_products(data):
    df = pd.DataFrame(data)
    if "name" not in df.columns:
        raise ValueError(f"'name' column missing. Found columns: {df.columns}")

    df["norm_name"] = df["name"].apply(normalize)

    grouped = df.groupby("norm_name")

    final = []
    for _, group in grouped:
        if len(group) > 1:
            best_price = group["price"].min()
            group["best_deal"] = group["price"] == best_price
            final.append(group)

    return pd.concat(final) if final else pd.DataFrame()

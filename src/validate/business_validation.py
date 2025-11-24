import pandas as pd

def validate_business(df):

    valid = []
    rejected = []

    for _, row in df.iterrows():
        if row["cantidad"] is None or row["cantidad"] <= 0:
            row["reason"] = "cantidad_invalida"
            rejected.append(row)
            continue

        if row["precio_unitario"] is None or row["precio_unitario"] <= 0:
            row["reason"] = "precio_unitario_invalido"
            rejected.append(row)
            continue

        valid.append(row)

    return pd.DataFrame(valid), pd.DataFrame(rejected)

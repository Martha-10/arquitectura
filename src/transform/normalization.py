import pandas as pd

def normalize(df):
    df = df.copy()

    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")

    numeric_cols = ["cantidad", "precio_unitario", "descuento", "costo_envio", "ventas_totales"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    print("[NORMALIZATION] Normalización completada.")
    return df

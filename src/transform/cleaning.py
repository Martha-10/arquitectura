def clean(df):
    df = df.copy()

    # Quitar espacios extra
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()

    print("[CLEAN] Limpieza básica completada.")
    return df

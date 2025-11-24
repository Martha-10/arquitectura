def validate_schema(df, required_cols):
    missing = [c for c in required_cols if c not in df.columns]

    if missing:
        raise ValueError(f"El CSV no cumple el esquema. Faltan columnas: {missing}")

    print("[SCHEMA] Validación de esquema OK.")

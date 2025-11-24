def map_dimensions(df, producto_map, cliente_map):
    df = df.copy()
    df["producto_fk"] = df["producto"].map(producto_map)
    df["tipo_cliente_fk"] = df["tipo_cliente"].map(cliente_map)

    print("[MAP] Dimensiones mapeadas.")
    return df

import pandas as pd

def load_facts(cur, df):

    cols = ["fecha", "ciudad", "tipo_venta",
            "producto_fk", "tipo_cliente_fk",
            "cantidad", "precio_unitario",
            "descuento", "costo_envio", "ventas_totales"]

    insert_sql = f"""
        INSERT INTO ventas ({', '.join(cols)})
        VALUES ({', '.join(['%s'] * len(cols))});
    """

    for row in df[cols].to_dict("records"):
        values = tuple(None if pd.isna(v) else v for v in row.values())
        cur.execute(insert_sql, values)

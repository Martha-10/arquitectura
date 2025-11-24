import pandas as pd
import yaml
from utils.schema_validator import validate_schema  # <--- IMPORTAMOS EL VALIDADOR

with open("config/settings.yaml", "r") as f:
    CFG = yaml.safe_load(f)

NEW_HEADERS = ['ciudad', 'fecha', 'producto', 'tipo_producto', 'cantidad', 'precio_unitario',
            'tipo_venta', 'tipo_cliente', 'descuento', 'costo_envio', 'ventas_totales']

def read_csv():
    # 1️⃣ Leer CSV y renombrar columnas
    df = pd.read_csv(
        CFG["csv_input"],
        header=0,
        names=NEW_HEADERS,
        encoding=CFG["encoding"],
        na_values=CFG["na_values"]
    )

    # 2️⃣ Validar que todas las columnas esperadas existan
    validate_schema(df, NEW_HEADERS)

    print("[EXTRACT] CSV leído y columnas validadas correctamente.")
    return df

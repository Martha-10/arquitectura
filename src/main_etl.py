from orchestrator.etl_steps import run_extract, run_transform, run_validation
from load.load_dimensions import load_dimension
from load.load_facts import load_facts
from transform.mapping_dimensions import map_dimensions
from utils.file_utils import save_curated
from utils.db_utils import get_conn

def main():

    # 1. EXTRACT
    df_raw = run_extract()

    # 2. TRANSFORM
    df_stage = run_transform(df_raw)

    # 3. VALIDATE
    df_valid = run_validation(df_stage)

    # 4. LOAD
    conn = get_conn()
    cur = conn.cursor()

    df_prod = df_valid[["producto", "tipo_producto"]].drop_duplicates()
    df_cli = df_valid[["tipo_cliente"]].drop_duplicates()

    producto_map = load_dimension(cur, "productos", df_prod,
                                  ["nombre_producto", "tipo_producto"],
                                  "producto_id", "nombre_producto")

    cliente_map = load_dimension(cur, "tipos_clientes", df_cli,
                                 ["nombre_tipo_cliente"],
                                 "tipo_cliente_id", "nombre_tipo_cliente")

    df_ready = map_dimensions(df_valid, producto_map, cliente_map)
    save_curated(df_ready)

    load_facts(cur, df_ready)

    conn.commit()
    conn.close()

    print("[ETL] Proceso completo.")

if __name__ == "__main__":
    main()

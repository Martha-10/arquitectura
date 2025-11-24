def load_dimension(cur, table_name, df_dim, cols_dim, key_col, value_col):
    value_map = {}
    
    insert_sql = f"""
        INSERT INTO {table_name} ({', '.join(cols_dim)})
        VALUES ({', '.join(['%s']*len(cols_dim))})
        ON CONFLICT DO NOTHING
        RETURNING {key_col};
    """
    select_sql = f"SELECT {key_col}, {value_col} FROM {table_name};"
    
    for index, row in df_dim.iterrows():
        try:
            cur.execute(insert_sql, tuple(row))
            res = cur.fetchone()
            if res:
                value_map[row[value_col]] = res[0]
        except Exception:
            pass
    
    # Traer todos los IDs actuales
    cur.execute(select_sql)
    for row in cur.fetchall():
        value_map[row[1]] = row[0]

    return value_map


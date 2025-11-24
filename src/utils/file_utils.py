def save_raw(df):
    df.to_csv("data/raw/raw.csv", index=False)
    print("[FILE] RAW guardado.")

def save_staging(df):
    df.to_csv("data/staging/staging.csv", index=False)
    print("[FILE] STAGING guardado.")

def save_rejected(df):
    df.to_csv("data/rejected/rejected.csv", index=False)
    print("[FILE] REJECTED guardado.")

def save_curated(df):
    df.to_csv("data/curated/curated.csv", index=False)
    print("[FILE] CURATED guardado.")

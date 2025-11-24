from extract.reader_csv import read_csv
from transform.cleaning import clean
from transform.normalization import normalize
from validate.business_validation import validate_business
from utils.file_utils import save_raw, save_staging, save_rejected, save_curated

def run_extract():
    df = read_csv()
    save_raw(df)
    return df

def run_transform(df):
    df_clean = clean(df)
    df_norm = normalize(df_clean)
    save_staging(df_norm)
    return df_norm

def run_validation(df):
    df_valid, df_rejected = validate_business(df)
    save_rejected(df_rejected)
    return df_valid

import psycopg2
import yaml

with open("config/settings.yaml", "r") as f:
    CFG = yaml.safe_load(f)

def get_conn():
    return psycopg2.connect(
        host=CFG["database"]["host"],
        database=CFG["database"]["name"],
        user=CFG["database"]["user"],
        password=CFG["database"]["password"]
    )

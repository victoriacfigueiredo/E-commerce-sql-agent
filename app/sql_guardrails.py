import re

FORBIDDEN_KEYWORDS = {
    "INSERT", "UPDATE", "DELETE", "DROP", "ALTER",
    "TRUNCATE", "ATTACH", "PRAGMA", "CREATE", "REPLACE"
}

ALLOWED_TABLES = {
    "dim_consumidores",
    "dim_produtos",
    "dim_vendedores",
    "fat_pedidos",
    "fat_pedido_total",
    "fat_itens_pedidos",
    "fat_avaliacoes_pedidos",
}

def normalize_sql(sql: str) -> str:
    return " ".join(sql.strip().split())

def validate_sql(sql: str) -> None:
    cleaned = normalize_sql(sql)
    upper_sql = cleaned.upper()

    if ";" in cleaned[:-1]:
        raise ValueError("Múltiplas instruções SQL não são permitidas.")

    if not (upper_sql.startswith("SELECT") or upper_sql.startswith("WITH")):
        raise ValueError("Apenas consultas de leitura são permitidas.")

    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", upper_sql):
            raise ValueError(f"Palavra proibida detectada: {keyword}")

def ensure_limit(sql: str, default_limit: int = 100) -> str:
    upper_sql = sql.upper()
    if "LIMIT" not in upper_sql:
        sql = sql.rstrip().rstrip(";") + f" LIMIT {default_limit}"
    return sql
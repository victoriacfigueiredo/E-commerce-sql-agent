def summarize_result(question: str, row_count: int, columns: list[str]) -> str:
    if row_count == 0:
        return "A consulta foi executada com sucesso, mas não retornou resultados."
    return (
        f"A consulta respondeu à pergunta '{question}' com {row_count} linha(s) "
        f"e as colunas {', '.join(columns)}."
    )
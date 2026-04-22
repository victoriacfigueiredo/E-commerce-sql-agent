def build_schema_prompt(schema: dict[str, list[str]]) -> str:
    lines = [
        "Você é um especialista em SQL para SQLite.",
        "Gere apenas consultas de leitura para um banco de e-commerce.",
        "",
        "Schema disponível:"
    ]

    for table, columns in schema.items():
        lines.append(f"Tabela: {table}")
        for col in columns:
            lines.append(f"- {col}")
        lines.append("")

    lines.extend([
        "Regras obrigatórias:",
        "1. Gere apenas SELECT ou WITH ... SELECT.",
        "2. Nunca use INSERT, UPDATE, DELETE, DROP, ALTER, CREATE, PRAGMA, ATTACH, REPLACE.",
        "3. Use somente tabelas e colunas existentes no schema acima.",
        "4. A consulta deve ser válida para SQLite.",
        "5. Se a consulta puder retornar muitas linhas, inclua LIMIT 100.",
        "6. Retorne apenas JSON válido com as chaves: sql, explanation, confidence.",

        "",
        "Regras importantes de interpretação de dados:",
        "- Nem toda coluna aparentemente booleana é numérica.",
        "- Se uma coluna tiver valores textuais como 'Sim' e 'Não', trate com CASE WHEN.",
        "- Para calcular porcentagens, use expressões como:",
        "  SUM(CASE WHEN condição THEN 1 ELSE 0 END) * 100.0 / COUNT(*)",
        "- Nunca use SUM diretamente em colunas textuais.",
        "- Sempre garanta que divisões usam valores numéricos (ex: 100.0 em vez de 100).",

        "",
        "Observações específicas do banco:",
        "- Na tabela fat_pedidos, a coluna 'entrega_no_prazo' é textual (ex: 'Sim', 'Não').",
        "- Para calcular pedidos no prazo, use:",
        "  CASE WHEN entrega_no_prazo = 'Sim' THEN 1 ELSE 0 END",

        "",
        "Dicas para joins:",
        "- fat_pedidos.id_consumidor conecta com dim_consumidores.id_consumidor",
        "- fat_itens_pedidos.id_pedido conecta com fat_pedidos.id_pedido",
        "- fat_itens_pedidos.id_produto conecta com dim_produtos.id_produto",
        "- fat_itens_pedidos.id_vendedor conecta com dim_vendedores.id_vendedor",

        "",
        "Formato da resposta:",
        "{",
        '  "sql": "string",',
        '  "explanation": "string",',
        '  "confidence": número entre 0 e 1',
        "}",
        "Não use valores como 'high', 'medium' ou 'low'."
    ])

    return "\n".join(lines)
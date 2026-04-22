import json
from google import genai
from app.config import GEMINI_API_KEY, MODEL_NAME
from app.schemas import AgentSQLResponse
from app.database import get_schema_info
from app.prompts import build_schema_prompt

client = genai.Client(api_key=GEMINI_API_KEY)


def normalize_confidence(value) -> float:
    if isinstance(value, (int, float)):
        return float(value)

    if isinstance(value, str):
        cleaned = value.strip().lower()

        mapping = {
            "high": 0.9,
            "medium": 0.6,
            "low": 0.3
        }

        if cleaned in mapping:
            return mapping[cleaned]

        try:
            return float(cleaned)
        except ValueError:
            pass

    return 0.5


def generate_sql(question: str) -> AgentSQLResponse:
    schema = get_schema_info()
    schema_prompt = build_schema_prompt(schema)

    prompt = f"""
{schema_prompt}

Pergunta do usuário:
{question}

Retorne apenas JSON válido.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    text = response.text.strip()

    text = (
        text.replace("```json", "")
            .replace("```", "")
            .strip()
    )

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError(f"Resposta do modelo não veio em JSON válido: {text}")

    return AgentSQLResponse(
        sql=data.get("sql", ""),
        explanation=data.get("explanation", ""),
        confidence=normalize_confidence(data.get("confidence", 0.5))
    )
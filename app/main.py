from fastapi import FastAPI, HTTPException
from app.schemas import AskRequest, AskResponse
from app.agent import generate_sql
from app.database import run_query, get_schema_info
from app.sql_guardrails import validate_sql, ensure_limit
from app.summarizer import summarize_result

app = FastAPI(title="E-commerce Text-to-SQL Agent")

@app.get("/schema")
def schema():
    return get_schema_info()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    try:
        agent_output = generate_sql(req.question)

        validate_sql(agent_output.sql)
        safe_sql = ensure_limit(agent_output.sql)

        df = run_query(safe_sql)

        columns = list(df.columns)
        rows = df.to_dict(orient="records")
        summary = summarize_result(req.question, len(df), columns)

        return AskResponse(
            question=req.question,
            sql=safe_sql,
            explanation=agent_output.explanation,
            confidence=agent_output.confidence,
            row_count=len(df),
            columns=columns,
            rows=rows,
            summary=summary
        )

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
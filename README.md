# 🛒 E-commerce SQL Agent

##  Descrição

Este projeto implementa um agente **Text-to-SQL** capaz de interpretar perguntas em linguagem natural e convertê-las em consultas SQL para análise de dados de um banco de e-commerce.

O sistema permite que usuários não técnicos realizem análises como vendas, logística, avaliações e comportamento de clientes diretamente via API.

---

##  Tecnologias Utilizadas

- **Python**
- **FastAPI**
- **SQLite3**
- **Google Gemini 2.5 Flash**
- **Pandas**
- **python-dotenv**

---

##  Funcionalidades

- Conversão de linguagem natural para SQL (Text-to-SQL)
- Execução segura (apenas consultas de leitura)
- Retorno estruturado com:
  - SQL gerada
  - Explicação
  - Resultados
-  Inspeção do schema do banco
-  Tratamento de erros do modelo e SQL

---

##  Estrutura do Projeto

```
app/
├── main.py              # FastAPI - endpoints da aplicação
├── agent.py             # Integração com Gemini - geração de SQL
├── database.py          # Conexão e execução no SQLite
├── config.py            # Configurações de ambiente
├── schemas.py           # Modelos Pydantic
├── prompts.py           # Construção do prompt para o modelo
├── sql_guardrails.py    # Validação e sanitização de SQL
└── summarizer.py        # Resumo dos resultados
```


---

## ⚙️ Instalação

### 1. Clone o repositório

```bash
git clone <URL_DO_REPO>
cd ecommerce-sql-agent

```

### 2. Crie e ative o ambiente virtual
```bash
python3 -m venv .venv
source .venv/bin/activate

```

### 3. Instale as dependências 
```bash
pip install -r requirements.txt

```
### 4. Configure a API key
- Crie um arquivo.env na raiz do projeto

```bash
GEMINI_API_KEY=sua_api_key_aqui

```
### 5. Execute a aplicação
```bash
uvicorn app.main:app --reload

```

### 6. Acesso à API

Swagger UI:  
http://127.0.0.1:8000/docs

---

## Endpoints

### Health Check
```http
GET /health
```
### Schema do Banco
```http
GET /schema
```
### Consulta Text-to-SQL
```http
POST /ask
```
####  Exemplo de requisição

```json
{
  "question": "quantidade de pedidos por status"
}

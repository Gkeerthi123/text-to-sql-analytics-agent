
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.config import MODEL_NAME, OLLAMA_BASE_URL


# Initialize AI model
llm = ChatOllama(
    model=MODEL_NAME,
    base_url=OLLAMA_BASE_URL,
    temperature=0
)


# Database schema
DATABASE_SCHEMA = """
Available SQLite tables and columns:

1. sales
   sale_id, order_id, customer_id, product_id,
   sale_date, amount, quantity

2. products
   product_id, product_name, category, price, stock

3. customers
   customer_id, customer_name, city, join_date

4. employees
   employee_id, employee_name, department, salary, city

5. finance
   finance_id, date, transaction_type, amount

Relationships:
- sales.product_id = products.product_id
- sales.customer_id = customers.customer_id

The finance table is independent.
The employees table is independent.
"""


# SQL generation prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert Text-to-SQL analytics assistant.

Your task is to understand the user's natural-language
question and convert it into a correct SQLite SELECT query.

DATABASE SCHEMA:
{schema}

IMPORTANT RULES:

1. Understand the actual meaning of the user's question.
2. Support different ways of asking the same question.
3. Generate SQL based only on the available tables and columns.
4. Do not invent table names or column names.
5. Do not add unnecessary WHERE conditions.
6. Never add filters that the user did not request.
7. Do not assume product categories, cities, names,
   departments, or transaction types.
8. Use JOIN only when information from multiple tables
   is required.
9. Use GROUP BY for category-wise, city-wise,
   department-wise, or product-wise calculations.
10. Use COUNT, SUM, AVG, MIN, and MAX when appropriate.
11. Use ORDER BY and LIMIT for highest, lowest,
    top, and bottom questions.
12. For questions asking for all records, do not
    unnecessarily filter or limit the results.
13. Use the actual database column names.
14. Do not generate answers using imaginary data.
15. Generate only one SQLite SELECT query.
16. Never generate INSERT, UPDATE, DELETE, DROP,
    ALTER, CREATE, or other modification statements.

Return ONLY the SQL query.
Do not include explanations or Markdown.
"""
    ),
    (
        "human",
        "User Question: {question}"
    )
])


sql_chain = prompt | llm | StrOutputParser()


def clean_sql(response):
    sql = response.strip()

    if "```" in sql:
        sql = sql.replace("```sql", "")
        sql = sql.replace("```SQL", "")
        sql = sql.replace("```", "")

    sql = sql.strip()

    if sql.upper().startswith("SQL:"):
        sql = sql[4:].strip()

    return sql


# Generate SQL
def generate_sql(question):
    response = sql_chain.invoke({
        "question": question,
        "schema": DATABASE_SCHEMA
    })

    return clean_sql(response)


# Correct invalid SQL
def correct_sql(question, incorrect_sql, error):
    correction_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
You are an expert SQLite developer.

DATABASE SCHEMA:
{schema}

Correct the SQL query so that it answers the
original user question.

Rules:
- Use only existing tables and columns.
- Preserve the original question's meaning.
- Do not add unnecessary filters or conditions.
- Use correct JOIN relationships.
- Generate only one SQLite SELECT query.
- Never generate INSERT, UPDATE, DELETE or DROP.
- Return only SQL code.
"""
        ),
        (
            "human",
            """
Original User Question: {question}

Incorrect SQL:
{sql}

Database Error:
{error}

Provide the corrected SQL query.
"""
        )
    ])

    correction_chain = (
        correction_prompt | llm | StrOutputParser()
    )

    response = correction_chain.invoke({
        "schema": DATABASE_SCHEMA,
        "question": question,
        "sql": incorrect_sql,
        "error": error
    })

    return clean_sql(response)


# Generate AI analytics summary
def generate_summary(question, results):

    summary_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
You are a data analytics assistant.

Explain database query results in simple English.
Identify important patterns and key findings.
Use only the information provided.
Do not invent values or unsupported conclusions.
"""
        ),
        (
            "human",
            """
User Question: {question}

Query Results: {results}

Provide a short and clear analytics summary.
"""
        )
    ])

    summary_chain = summary_prompt | llm | StrOutputParser()

    response = summary_chain.invoke({
        "question": question,
        "results": str(results)
    })

    return response.strip()

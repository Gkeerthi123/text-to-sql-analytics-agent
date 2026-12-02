from src.sql_agent import generate_sql
from src.query_engine import run_sql_query

# Ask a question
question = "What is the highest priced product?"

# Generate SQL using AI
sql = generate_sql(question)

print("\nUser Question:")
print(question)

print("\nGenerated SQL:")
print(sql)

# Validate, correct if needed, and execute SQL
result = run_sql_query(question, sql)

print("\nFinal SQL:")
print(result["sql"])

print("\nDatabase Result:")

if result["success"]:
    for row in result["results"]:
        print(row)
else:
    print("Error:", result["error"])
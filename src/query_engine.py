from src.database import execute_query
from src.sql_validator import validate_sql
from src.sql_agent import correct_sql


def run_sql_query(question, sql):
    try:
        # First validation
        is_valid, message = validate_sql(sql)

        # Automatically correct invalid SQL
        if not is_valid:
            sql = correct_sql(question, sql, message)

            # Validate corrected SQL
            is_valid, message = validate_sql(sql)

            if not is_valid:
                return {
                    "success": False,
                    "columns": [],
                    "results": [],
                    "error": message,
                    "sql": sql
                }

        # Execute SQL
        columns, rows = execute_query(sql)

        results = [
            dict(zip(columns, row))
            for row in rows
        ]

        return {
            "success": True,
            "columns": columns,
            "results": results,
            "error": None,
            "sql": sql
        }

    except Exception as error:
        return {
            "success": False,
            "columns": [],
            "results": [],
            "error": str(error),
            "sql": sql
        }
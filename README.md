
# Text-to-SQL Multi-Domain Analytics Agent

## Project Overview

The Text-to-SQL Multi-Domain Analytics Agent is an AI-powered application that converts natural language questions into SQL queries and retrieves information from a database.

Users can ask questions in simple English about Sales, Products, Customers, Employees, and Finance.

The application generates SQL queries, validates them, executes them using SQLite, and displays the results through tables, charts, and AI-generated summaries.

## Features

- Natural Language to SQL Generation
- AI-powered SQL generation using Llama 3.2
- SQL query validation
- Automatic SQL correction for validation errors
- SQLite database integration
- Multi-domain data analytics
- Interactive Streamlit interface
- Data visualization using Plotly
- AI-generated analytics summaries
- LangGraph-based workflow

## Technologies Used

- Python 3.12
- LangChain
- LangGraph
- Ollama
- Llama 3.2
- SQLite
- Pandas
- Streamlit
- Plotly
- SQLAlchemy

## Database Tables

The project uses five database tables:

1. Sales
2. Products
3. Customers
4. Employees
5. Finance

## Project Architecture

User Question
      |
      v
LangGraph Workflow
      |
      v
SQL Generation (Llama 3.2)
      |
      v
SQL Validation and Correction
      |
      v
SQLite Query Execution
      |
      v
Query Results
      |
      v
AI-Generated Summary
      |
      v
Data Visualization
      |
      v
Streamlit Interface

## Project Structure

Text_to_SQL_Agent/
|
|-- app.py
|-- test_sql.py
|-- README.md
|
|-- data/
|   |-- create_data.py
|   |-- sales.csv
|   |-- products.csv
|   |-- customers.csv
|   |-- employees.csv
|   |-- finance.csv
|
|-- database/
|   |-- create_database.py
|   |-- analytics.db
|
|-- src/
|   |-- config.py
|   |-- database.py
|   |-- sql_agent.py
|   |-- query_engine.py
|   |-- sql_validator.py
|   |-- agent_graph.py
|
|-- charts/
|
|-- venv/

## Installation and Setup

### 1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Navigate to the Project Folder

cd Text_to_SQL_Agent

### 3. Create a Virtual Environment

python -m venv venv

### 4. Activate Virtual Environment

Windows:

venv\Scripts\activate

### 5. Install Required Packages

pip install langchain langchain-community langchain-ollama langgraph streamlit plotly pandas sqlalchemy

### 6. Install Ollama

Download Ollama and install it.

Download the Llama 3.2 model:

ollama pull llama3.2

### 7. Create the Database

python data/create_data.py

python database/create_database.py

### 8. Run the Application

streamlit run app.py

## Sample Questions

- What is the highest priced product?
- What is the price of Laptop?
- Show total sales by product.
- Which employee has the highest salary?
- What is the average product price?

## Expected Output

The application displays:

1. Generated SQL Query
2. Query Results in a Table
3. AI Analytics Summary
4. Interactive Data Visualization

## Future Enhancements

- Support for additional database systems
- Advanced analytics and reporting
- More visualization options
- Improved SQL error handling

## Author

Keerthi Gudapati

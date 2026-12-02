
import streamlit as st
import pandas as pd
import plotly.express as px

from src.agent_graph import run_agent


# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Text-to-SQL Analytics Agent",
    page_icon="📊",
    layout="wide"
)


# --------------------------------
# Application Title
# --------------------------------

st.title("Text-to-SQL Multi-Domain Analytics Agent")

st.write(
    "Ask questions about Sales, Products, Customers, "
    "Employees, and Finance."
)

st.divider()


# --------------------------------
# User Question
# --------------------------------

question = st.text_input(
    "Enter your question:",
    placeholder="Example: What is the highest priced product?"
)


# --------------------------------
# Run Agent
# --------------------------------

if st.button("Run Query", type="primary"):

    if question.strip():

        with st.spinner("AI Agent is processing your question..."):

            try:

                # Run complete LangGraph workflow
                result = run_agent(question)

                # Display Generated SQL
                st.subheader("Generated SQL")

                st.code(
                    result["sql"],
                    language="sql"
                )

                if result["success"]:

                    # Display Query Results
                    st.subheader("Query Results")

                    df = pd.DataFrame(result["results"])

                    if not df.empty:

                        st.dataframe(
                            df,
                            use_container_width=True
                        )

                        # AI Summary
                        st.subheader("AI Analytics Summary")

                        st.write(result["summary"])

                        # Automatic Chart Generation
                        numeric_columns = df.select_dtypes(
                            include="number"
                        ).columns.tolist()

                        categorical_columns = df.select_dtypes(
                            exclude="number"
                        ).columns.tolist()

                        if numeric_columns and categorical_columns:

                            st.subheader("Data Visualization")

                            fig = px.bar(
                                df,
                                x=categorical_columns[0],
                                y=numeric_columns[0],
                                title="Analytics Bar Chart",
                                text=numeric_columns[0]
                            )

                            st.plotly_chart(
                                fig,
                                use_container_width=True
                            )

                        elif len(numeric_columns) >= 2:

                            st.subheader("Data Visualization")

                            fig = px.bar(
                                df,
                                x=numeric_columns[0],
                                y=numeric_columns[1],
                                title="Analytics Bar Chart"
                            )

                            st.plotly_chart(
                                fig,
                                use_container_width=True
                            )

                    else:

                        st.info("No records found.")

                else:

                    st.error(result["error"])

            except Exception as error:

                st.error(f"Something went wrong: {error}")

    else:

        st.warning("Please enter a question.")


# --------------------------------
# Footer
# --------------------------------

st.divider()

st.caption(
    "Powered by Python, LangChain, LangGraph, "
    "Ollama, SQLite, Streamlit and Plotly"
)

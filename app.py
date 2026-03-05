import streamlit as st
import pandas as pd
from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain_groq import ChatGroq

# -------------------------------
# GROQ API KEY
# -------------------------------
API_KEY = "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"

# -------------------------------
# Streamlit UI
# -------------------------------
st.title("📊 AI Data Analyst")
st.write("Ask questions about your dataset")

# Load dataset
df = pd.read_excel("50_Sales_Dataset.xlsx")

# Show dataset preview
st.subheader("Dataset Preview")
st.dataframe(df.head())

# Initialize LLM
llm = ChatGroq(
    groq_api_key=API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0
)

# Create agent
agent = create_pandas_dataframe_agent(
    llm,
    df,
    verbose=False,
    allow_dangerous_code=True
)

# User question input
question = st.text_input("Ask a question about the dataset")

if st.button("Analyze"):
    if question:
        with st.spinner("Analyzing data..."):
            response = agent.invoke({"input": question})
            st.success("Answer:")
            st.write(response["output"])
import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Get API key from .env
API_KEY = os.getenv("GROQ_API_KEY")

# Initialize LLM
llm = ChatGroq(
    groq_api_key=API_KEY,
    model_name="llama-3.1-8b-instant"
)

# Streamlit UI
st.title("📊 AI Data Analyst")
st.write("Ask questions about your dataset")

# Upload dataset
uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx"])

if uploaded_file:
    
    # Read dataset
    df = pd.read_excel(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    # Create AI agent
    agent = create_pandas_dataframe_agent(
        llm,
        df,
        verbose=True,
        allow_dangerous_code=True,
         max_iterations=20
    )

    # User question
    question = st.text_input("Ask a question about the data")

    if question:
        with st.spinner("Analyzing data..."):
            response = agent.run(question)

        st.subheader("Answer")
        st.write(response)
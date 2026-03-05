import pandas as pd
from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain_groq import ChatGroq

# -------------------------------
# GROQ API KEY
# -------------------------------
API_KEY = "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"

# -------------------------------
# Load Dataset (Excel file)
# -------------------------------
df = pd.read_excel("50_Sales_Dataset.xlsx")

# -------------------------------
# Initialize LLM
# -------------------------------
llm = ChatGroq(
    groq_api_key=API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0
)

# -------------------------------
# Create AI Data Analyst Agent
# -------------------------------
agent = create_pandas_dataframe_agent(
    llm,
    df,
    verbose=True,
    allow_dangerous_code=True
)

# -------------------------------
# Ask Question
# -------------------------------
question = input("Ask a question about the dataset: ")

response = agent.run(question)

print("\nAI Answer:")
print(response)
# app.py
# 🧠 LangChain Core Concepts App (LLM + RAG + Router)

import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document
from langchain_core.runnables import RunnablePassthrough
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# =========================
# 🔐 API KEY SETUP
# =========================
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
os.environ["GROQ_API_KEY"] = "Your_GROQ_API_KEY_Here" # Replace with your actual API key or ensure it's set in the .env file

# =========================
# 🧠 LLM SETUP
# =========================
llm = ChatGroq(
    model_name="llama-3.1-8b-instant",
    temperature=0
)

# =========================
# ✍️ BASIC PROMPT CHAIN
# =========================
prompt = ChatPromptTemplate.from_template(
    "Explain this topic in simple terms: {topic}"
)

simple_chain = prompt | llm | StrOutputParser()

# =========================
# 📄 SAMPLE DOCUMENTS (RAG)
# =========================
docs = [
    Document(page_content="AI is the simulation of human intelligence."),
    Document(page_content="Machine learning is a subset of AI."),
    Document(page_content="Deep learning uses neural networks with many layers.")
]

# =========================
# 🔍 VECTOR STORE (FAISS)
# =========================
embedding = HuggingFaceEmbeddings()
vectorstore = FAISS.from_documents(docs, embedding)
retriever = vectorstore.as_retriever()

# =========================
# 🧠 RAG CHAIN
# =========================
rag_prompt = ChatPromptTemplate.from_template(
    "Answer based on context:\n{context}\n\nQuestion: {question}"
)

rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | rag_prompt
    | llm
    | StrOutputParser()
)

# =========================
# 🔀 ROUTER FUNCTION
# =========================
def router(query: str):
    if "code" in query.lower():
        return "code"
    elif "ai" in query.lower():
        return "rag"
    else:
        return "general"

# =========================
# 🚀 MAIN APP FUNCTION
# =========================
def main():
    print("\n🧠 LangChain Core Concepts App")
    print("--------------------------------")

    while True:
        query = input("\nEnter your query (or type 'exit'): ")

        if query.lower() == "exit":
            print("👋 Exiting App...")
            break

        route = router(query)
        print(f"\n🔀 Routed to: {route}")

        # =========================
        # 🧠 RAG RESPONSE
        # =========================
        if route == "rag":
            response = rag_chain.invoke(query)
            print("\n📌 Response:\n", response)

        # =========================
        # 🧠 GENERAL LLM RESPONSE
        # =========================
        else:
            response = simple_chain.invoke({"topic": query})
            print("\n📌 Response:\n", response)

# =========================
# ▶️ RUN APP
# =========================
if __name__ == "__main__":
    main()
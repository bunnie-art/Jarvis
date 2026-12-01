import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_anthropic import ChatAnthropic
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from src.prompts.prompts import RAG_SEARCH_PROMPT_TEMPLATE
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vectorstore = Chroma(persist_directory="db", embedding_function=embeddings)

# Semantic vector search
vectorstore_retreiver = vectorstore.as_retriever(search_kwargs={"k": 3})

prompt = ChatPromptTemplate.from_template(RAG_SEARCH_PROMPT_TEMPLATE)

llm = ChatAnthropic(model="claude-3-5-sonnet-latest", api_key=os.getenv("ANTHROPIC_API_KEY"))

# build retrieval chain using LCEL
# this will take the user query and generate the answer
rag_chain = (
    {"context": vectorstore_retreiver, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

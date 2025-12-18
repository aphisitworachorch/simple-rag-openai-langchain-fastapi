import os

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

load_dotenv()

EMBEDDINGS = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

LLM = ChatOpenAI(
    model="gpt-5-nano",
    temperature=0
)

COLLECTION_NAME = "ap_kb"

CONNECTION = os.getenv("DB_CONNECTION", "")
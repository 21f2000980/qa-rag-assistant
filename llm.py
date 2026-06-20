# from langchain_google_genai import (
#     ChatGoogleGenerativeAI,
#     GoogleGenerativeAIEmbeddings
# )

# from config import (
#     LLM_MODEL,
#     EMBEDDING_MODEL
# )


# def get_llm():

#     return ChatGoogleGenerativeAI(
#         model=LLM_MODEL,
#         temperature=0
#     )


# def get_embeddings():

#     return GoogleGenerativeAIEmbeddings(
#         model=EMBEDDING_MODEL
#     )




from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings

from config import (
    LLM_MODEL,
    EMBEDDING_MODEL
)

def get_llm():

    return ChatGoogleGenerativeAI(
        model=LLM_MODEL,
        temperature=0
    )

def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )
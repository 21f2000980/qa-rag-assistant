from langchain_community.vectorstores import FAISS

from config import VECTOR_STORE_PATH
from llm import get_embeddings


def load_vector_store():

    embeddings = get_embeddings()

    db = FAISS.load_local(
        VECTOR_STORE_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db
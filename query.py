# import pickle

# from sklearn.metrics.pairwise import cosine_similarity
# from dotenv import load_dotenv

# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()


# def main():

#     print("Loading vector store...")

#     with open("vector_store/chunks.pkl", "rb") as f:
#         chunks = pickle.load(f)

#     with open("vector_store/vectorizer.pkl", "rb") as f:
#         vectorizer = pickle.load(f)

#     with open("vector_store/vectors.pkl", "rb") as f:
#         vectors = pickle.load(f)

#     llm = ChatGoogleGenerativeAI(
#         model="gemini-2.5-flash",
#         temperature=0
#     )

#     print("QA Assistant Ready!")
#     print("Type 'exit' to quit.\n")

#     while True:

#         question = input("Ask Question: ")

#         if question.lower() == "exit":
#             break

#         query_vector = vectorizer.transform([question])

#         similarities = cosine_similarity(
#             query_vector,
#             vectors
#         )[0]

#         top_indices = similarities.argsort()[-3:][::-1]

#         context = "\n\n".join(
#             chunks[i]
#             for i in top_indices
#         )

#         prompt = f"""
# You are a question answering assistant.

# Answer ONLY from the provided context.

# If the answer is not found in the context,
# reply exactly:

# I don't know based on the provided document.

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

#         response = llm.invoke(prompt)

#         print("\nAnswer:")
#         print(response.content)
#         print("\n" + "=" * 60 + "\n")


# if __name__ == "__main__":
#     main()



import pickle
from dotenv import load_dotenv

from sklearn.metrics.pairwise import cosine_similarity

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def main():

    print("Loading vector store...")

    with open("vector_store/chunks.pkl", "rb") as f:
        chunks = pickle.load(f)

    with open("vector_store/vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)

    with open("vector_store/vectors.pkl", "rb") as f:
        vectors = pickle.load(f)

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0
    )

    print("\nQA Assistant Ready!")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("Ask Question: ").strip()

        if question.lower() == "exit":
            break

        query_vector = vectorizer.transform([question])

        similarities = cosine_similarity(
            query_vector,
            vectors
        )[0]

        max_score = similarities.max()

        # If retrieval is very weak
        if max_score < 0.05:
            print("\nAnswer:")
            print("I don't know based on the provided document.")
            print("\n" + "=" * 60 + "\n")
            continue

        top_k = 5

        top_indices = similarities.argsort()[-top_k:][::-1]

        context = "\n\n".join(
            chunks[i]
            for i in top_indices
        )

        prompt = f"""
You are a question-answering assistant.

Use ONLY the provided context.

Do not use outside knowledge.

If the answer cannot be found in the context,
respond exactly:

I don't know based on the provided document.

Context:
{context}

Question:
{question}

Answer:
"""

        try:

            response = llm.invoke(prompt)

            print("\nAnswer:")
            print(response.content)

        except Exception as e:

            print("\nError:")
            print(str(e))

        print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    main()
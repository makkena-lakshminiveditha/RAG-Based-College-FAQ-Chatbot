
import os
import pandas as pd
import faiss

from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer


# --------------------------------
# 1. Load environment variables
# --------------------------------

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Read API key from Streamlit Cloud Secrets if not found locally
if not api_key:
    try:
        import streamlit as st
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file or Streamlit Secrets.")

client = Groq(api_key=api_key)


# --------------------------------
# 2. Load and clean dataset
# --------------------------------

df = pd.read_csv("dataset/college_faq.csv")

df = df.dropna()
df = df.drop_duplicates()
df = df.reset_index(drop=True)

print("Total records:", len(df))


# --------------------------------
# 3. Prepare documents
# --------------------------------

documents = []

for _, row in df.iterrows():

    text = f"""
    Question: {row['question']}
    Answer: {row['answer']}
    Category: {row['category']}
    """

    documents.append(text)

print("Documents prepared:", len(documents))


# --------------------------------
# 4. Load embedding model
# --------------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")


# --------------------------------
# 5. Generate embeddings
# --------------------------------

embeddings = model.encode(
    documents,
    convert_to_numpy=True,
    normalize_embeddings=True
)

print("Embedding shape:", embeddings.shape)


# --------------------------------
# 6. Create FAISS index
# --------------------------------

dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(embeddings)

print("FAISS index created successfully!")


# --------------------------------
# 7. Retrieve relevant context
# --------------------------------


def retrieve_context(question):

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, indices = index.search(query_embedding, 3)

    retrieved_docs = []

    for score, idx in zip(scores[0], indices[0]):

        if idx != -1 and score >= 0.35:

            retrieved_docs.append({
                "document": documents[idx],
                "score": float(score),
                "row_id": int(df.iloc[idx]["id"])
            })

    return retrieved_docs


# --------------------------------
# 8. Generate grounded answer
# --------------------------------


def generate_answer(question):

    context = retrieve_context(question)

    if not context:
        return (
            "I could not find this information in the provided dataset.",
            []
        )

    context_text = "\n".join(
        item["document"] for item in context
    )

    prompt = f"""
    Answer using ONLY the retrieved context.

    Do not use outside knowledge.
    Do not invent facts.

    If the answer is unavailable, respond exactly:
    I could not find this information in the provided dataset.

    Retrieved Context:
    {context_text}

    User Question:
    {question}

    Answer:
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "Answer only using the supplied dataset context."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1,
        max_completion_tokens=200
    )

    answer = response.choices[0].message.content.strip()

    return answer, context



# --------------------------------
# 9. Test chatbot
# --------------------------------
if __name__ == "__main__":

    question = "Where is the college located?"

    answer, sources = generate_answer(question)

    print("\nUser:", question)

    print("\nChatbot:", answer)

    print("\nRetrieved Sources:")

    for source in sources:
        print(source)
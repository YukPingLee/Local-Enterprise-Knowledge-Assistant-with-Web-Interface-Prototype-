from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import ollama
import pickle

with open("chunk_batch.pkl", "rb") as f:
    chunk_batch = pickle.load(f)

embedding_model = SentenceTransformer("BAAI/bge-base-en-v1.5")


dimension = 768

index = faiss.read_index("faiss_index.bin")


def ask_rag(question):

    query_embedding = embedding_model.encode(
        [question],
        convert_to_numpy = True
    )

    _, indices = index.search(np.float32(query_embedding),k = 3)

    print("indices retrieved, passing them to the LM.")

    context = ""

    # for idx in indices[0]:
    #     context += chunk_batch[idx]
    #     context += "\n\n"

    print("indices retrieved, passing them to the LM.")

    response = ollama.chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "user",
                "content": f"""

                Context:
                {context}

                Question:
                {question}
                """
            }
        ]
    )

    return response.message.content



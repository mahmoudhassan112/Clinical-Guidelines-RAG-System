from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# from langchain_community.retrievers import BM25Retriever
# from main import split_final_document as documents
# import pickle

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
# bm25_retriever = BM25Retriever.from_documents(
#     documents,
#     k=3,
# )
# with open("bm25_retriever.pkl", "wb") as f:
#     pickle.dump(bm25_retriever, f)

# with open("bm25_retriever.pkl", "rb") as f:
#     bm25_retriever = pickle.load(f)
# print(type(docs))
# # print(type(docs[0]))
# bm25_retriever = BM25Retriever.from_documents(
#     docs,
#     k=3
# )

vectorstore = Chroma(
    persist_directory="medical_guidelines", embedding_function=embeddings
)
# from chromadb.config import Settings

# # optional debug
# print(vectorstore._collection.count())  # shows number of vectors

vector_retriever = vectorstore.as_retriever(
    search_type="similarity", search_kwargs={"k": 3}
)


def hybrid_search(query: str, k: int = 5):
    # bm25_docs = bm25_retriever.invoke(query)
    vector_docs = vector_retriever.invoke(query)

    # Deduplicate by content
    seen = set()
    combined = []
    # remove bm25_docs
    for doc in vector_docs:
        if doc.page_content not in seen:
            combined.append(doc)
            seen.add(doc.page_content)

    return combined[:k]

from hybrid_search.hybrid_search import hybrid_search

# specify function to build context from retrieved documents


def build_context(query: str) -> str:
    docs = hybrid_search(query)
    return "\n\n".join(doc.page_content for doc in docs)

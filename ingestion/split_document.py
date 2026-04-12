#import necessary libraries
from langchain_text_splitters import RecursiveCharacterTextSplitter

# function to split a document into smaller chunks based on a specified delimiter and maximum chunk size.
def split_document(document:list) -> list:
    # initialize the text splitter
    text_splitter = RecursiveCharacterTextSplitter(
                chunk_size = 1000,
                chunk_overlap = 200
            )
    # list to hold the split documents
    split_docs = []
    # iterate through each document
    for doc in document:
        # split the document into smaller chunks
        chunks = text_splitter.split_documents(doc)
        split_docs.extend(chunks)
    return split_docs
        

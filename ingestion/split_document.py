#import necessary libraries
from langchain_text_splitters import RecursiveCharacterTextSplitter

# function to split a document into smaller chunks based on a specified delimiter and maximum chunk size.
def split_document(documents:list) -> list:
    # initialize the text splitter
    text_splitter = RecursiveCharacterTextSplitter(
                chunk_size = 1000,
                chunk_overlap = 200
            )
    return text_splitter.split_documents(documents)

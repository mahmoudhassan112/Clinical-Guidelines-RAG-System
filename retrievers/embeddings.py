#import nessecessary libraries
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# function to create and store embeddings in a local Chroma vector database
def create_and_store_in_db(documents):
# Initialize Hugging Face embeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    # Create a Chroma vector store from the documents and embeddings
    vector_store = Chroma.from_documents(documents = documents, 
                                            embedding=embeddings, 
                                            persist_directory= "medical_guidelines"
                                            )
    # Return the created vector store
    return vector_store
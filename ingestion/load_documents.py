# import necessary libraries
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import UnstructuredHTMLLoader
# function to load PDFs from a directory
def load_pdfs_from_directory(directory_path , source):
    pdf_texts = []
    documents = []
    # iterate through all files in the directory
    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)
        if filename.endswith('.pdf'):
            # load the PDF using PyPDFLoader
            loader = PyPDFLoader(file_path)
            documents = loader.load()
        elif filename.endswith('.html'):
            loader = UnstructuredHTMLLoader(file_path)
            documents = loader.load()
        # add metadata to each document
        for doc in documents:
            doc.metadata['source'] = source
            doc.metadata['filename'] = filename
                
            # append the loaded documents to the list
            pdf_texts.append(documents)
    return pdf_texts





# import necessary libraries
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import UnstructuredHTMLLoader


# function to load PDFs from a directory
def load_pdfs_from_directory(directory_path:str, source:str)->list:
    pdf_texts = []
    documents = []
    # iterate through all files in the directory
    for filename in os.listdir(directory_path):
        # skip filename like .DS_Store
        if filename.startswith("."):
            continue
        if not (filename.endswith((".html", ".pdf"))):
            raise ValueError(
                f"Load Doucuments Don't Support your current file path {filename}"
            )

        file_path = os.path.join(directory_path, filename)
        if filename.endswith(".pdf"):
            # load the PDF using PyPDFLoader
            pdf_loader = PyPDFLoader(file_path)
            documents = pdf_loader.load()
        elif filename.endswith(".html"):
            html_loader = UnstructuredHTMLLoader(file_path)
            documents = html_loader.load()
        # add metadata to each document
        for doc in documents:
            if not doc.page_content or not doc.page_content.strip():
                continue
            doc.metadata["source"] = source
            doc.metadata["filename"] = filename

            # append the loaded documents to the list
            pdf_texts.append(doc)
    return pdf_texts

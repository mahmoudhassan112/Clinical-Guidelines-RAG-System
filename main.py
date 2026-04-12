#import necessary modules
from ingestion.load_documents import load_pdfs_from_directory
from ingestion.clean_document import clean_document_text
from ingestion.split_document import split_document
from retrievers.embeddings import create_and_store_in_db
# spceify HTML FILES directory and load documents
HTML_FILES_path = 'data/HTML FILES'
HTML_FILES_documents = load_pdfs_from_directory(HTML_FILES_path ,'HTML_FILES')
print(f'Loaded {len(HTML_FILES_documents)} HTML documents from {HTML_FILES_path}')
print(HTML_FILES_documents[0][0])  # print the content of the first page
# # specify PDFS directory containing PDFs
PDFS_path = 'data/PDF FILES'
# # load documents from the specified directory
PDFS_documents = load_pdfs_from_directory(PDFS_path ,'PDF_FILES')
print(f'Loaded {len(PDFS_documents)} PDF documents from {PDFS_path}')
print(PDFS_documents[0][0])  # print the content of the first page
# combine all loaded documents into a single list
final_document =  PDFS_documents+ HTML_FILES_documents
# print the total number of loaded documents
print(f'Total loaded PDF documents: {len(final_document)}')
# clean the loaded document texts
cleaned_final_document = clean_document_text(final_document)
print(cleaned_final_document[0][0])  # print the cleaned content of the first page from first document for verification
# split the cleaned documents into smaller chunks
split_final_document = split_document(cleaned_final_document)
#print first chunks for verification
print(split_final_document[0])# print the first chunk of the first document for verification
# total number of chunks after splitting
print(f'Total number of chunks after splitting: {len(split_final_document)}')
# create and store embeddings in Chroma vector database
# vector_store = create_and_store_in_db(split_final_document)



    
   

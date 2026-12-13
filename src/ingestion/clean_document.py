# function to clean document text by removing extra whitespace and special characters
def clean_document_text(documents: list) -> list:
        for doc in documents:
                  doc.page_content = " ".join(doc.page_content.split()).strip()
            
        return documents
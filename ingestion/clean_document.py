# function to clean document text by removing extra whitespace and special characters
def clean_document_text(document:list) -> list:
    # iterate through each document and clean its text
    for doc in document:
        # create a new list to hold cleaned pages
        for page in doc:
            # remove extra whitespace and special characters
            cleaned_text = ' '.join(page.page_content.split())
            # remove '\n' and '\r' characters
            cleaned_text = cleaned_text.replace('\n', ' ').replace('\r', ' ')
            page.page_content = cleaned_text
    return document

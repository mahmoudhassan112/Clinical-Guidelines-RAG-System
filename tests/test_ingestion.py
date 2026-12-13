import pytest
from ingestion.clean_document import clean_document_text
from ingestion.load_documents import load_pdfs_from_directory
from ingestion.split_document import split_document
from collections import defaultdict
import os
import  pdb


# Create test class for ingestion
class TestIngestion:
    @pytest.fixture(scope = "class")
    def load_documents(self):
        
        html_docs = load_pdfs_from_directory("data/HTML FILES", "HTML FILES")
        pdf_docs = load_pdfs_from_directory("data/PDF FILES", "PDF FILES")

        return html_docs , pdf_docs

    def test_load_pdf_documents(self , load_documents):
        # inside test_load_pdf_documents:
        pages_by_file = defaultdict(list)
        _ , pdf_documents=load_documents

        assert pdf_documents != []

        for doc in pdf_documents:
            # checks based on each document in documents
            assert doc.metadata.keys()
            assert isinstance(doc.page_content,str)

            assert doc.page_content.strip() != ""
            assert "source" in doc.metadata

            assert "filename" in doc.metadata
            assert doc.metadata["source"] == "PDF FILES"

            assert "page" in doc.metadata

            pages_by_file[doc.metadata["filename"]].append(doc.metadata["page"])

        for filename, pages in pages_by_file.items():
              assert len(set(pages)) == len(pages), f"Duplicate pages in {filename}"

    def test_load_html_documents(self , load_documents):

        html_documents , _ =load_documents

        assert html_documents != []

        for doc in html_documents:
            # checks based on each document in documents
            assert doc.metadata.keys()
            assert isinstance(doc.page_content,str)

            assert doc.page_content.strip() != ""
            assert "source" in doc.metadata

            assert "filename" in doc.metadata
            assert doc.metadata["source"] == "HTML FILES"

            assert "<html" not in doc.page_content.lower()
            assert "<script" not in doc.page_content.lower()

    def test_clean_documents(self , load_documents):
      html_docs , pdf_docs = load_documents
      cleaned_documents = clean_document_text(html_docs + pdf_docs)
   
      assert len(cleaned_documents) > 0

      for doc in cleaned_documents:

        assert isinstance(doc.page_content, str)
        assert "\n" not in doc.page_content

        assert "\r" not in doc.page_content
        assert "  " not in doc.page_content

    def test_split_documents(self , load_documents):


        html_docs , pdf_docs = load_documents
        cleaned_documents = clean_document_text(html_docs + pdf_docs)

        final_documents = split_document(cleaned_documents)
        assert len(final_documents) > 0

        for doc in final_documents:
            assert doc.page_content != ""

      
      
                    
    


    
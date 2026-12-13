# Clinical Guidelines RAG

A Retrieval-Augmented Generation (RAG) system for querying clinical and medical guideline documents using hybrid search and LLM-powered responses.

## Overview

This project enables users to ask medical or clinical questions and receive grounded answers based on trusted guideline documents. It combines traditional keyword retrieval (BM25), semantic search, and language models to improve accuracy and relevance.

## Features

- Clinical guideline document ingestion
- Hybrid retrieval (BM25 + semantic search)
- LLM-based answer generation
- Modular retriever and chain architecture
- Evaluation pipeline
- API support
- Extendable project structure<br>
[![CI](https://github.com/mahmoudhassan112/Clinical-Guidelines-RAG-System/actions/workflows/CI.yml/badge.svg)](https://github.com/mahmoudhassan112/Clinical-Guidelines-RAG-System/actions/workflows/CI.yml)<br>
## Project Structure

```text
Clinical-Guidelines-RAG-System/
├── src/
│   ├── chains/
│   ├── hybrid_search/
│   ├── ingestion/
│   ├── prompts/
│   ├── retrievers/
│   └── main.py
├── tests/
│   └── test_ingestion.py
├── data/
├── scripts/
├── pytest.ini 
├── requirements.txt
├── .gitignore
└── README.md
```

## Clone the repository

```text
git clone https://github.com/yourusername/clinical-guidelines-rag.git
cd clinical-guidelines-rag
```

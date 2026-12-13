# import nessesary libraries
from langchain_core.prompts import PromptTemplate

# function to create a prompt template for question answering
def create_prompt_template():
    # Define the template string with placeholders for context and question
    template = """You are a helpful clinical guidelines assistant. Use the following context to answer the query at the end. 
    If the answer is not contained within the context, respond with "I don't know",
    If the context is related but incomplete, answer using the closest explanation.
    Do NOT say "I don't know" unless the topic is completely missing.

    Context:
    {context}

    Question:
    {query}

    Answer:"""
    
    # Create a PromptTemplate object using the defined template
    prompt_template = PromptTemplate(
        input_variables=["context", "query"],
        template=template
    )
    
    # Return the created prompt template
    return prompt_template
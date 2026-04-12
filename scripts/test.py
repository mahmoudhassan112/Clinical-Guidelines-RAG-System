# from prompts.create_prompt_template import create_prompt_template
# from langchain_core.runnables import RunnablePassthrough ,RunnableLambda
# from hybrid_search.context import build_context
# from chains.create_llm import create_llm
from hybrid_search.context import build_context
from thefuzz import fuzz
# create user query
user_query = "what are the guidelines for headache"
# user_query1 = "what is h"
# create llm instance 
print(build_context(user_query))
# print("###########")
# user_query1 = "what is cold"

# print(fuzz.WRatio(build_context(user_query) , build_context(user_query1)))
# llm = create_llm()
# prompt_template = create_prompt_template()
# chain = ({"context": RunnableLambda(build_context) , "query": RunnablePassthrough()}) | prompt_template | llm
# result = chain.invoke(user_query)
# print(result.content)
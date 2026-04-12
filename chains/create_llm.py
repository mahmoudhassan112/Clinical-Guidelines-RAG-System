from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
import os 
# get api_key from environment variable
api_key = os.getenv("GEMINI_API_KEY")
# function to create and return a HuggingFace LLM instance with specified temperature and model name.
def create_llm(temperature=0, model_name="gemini-2.5-flash"):
 
   """
   Create and return a HuggingFace LLM instance with specified temperature and model name.
   Args:
         temperature (float): The temperature setting for the LLM. Default is 0.
         model_name (str): The name of the OPENAI model to use. Default is "emini-2.5-flash".
   Returns:
         LLM: An instance of HuggingFacePipeline configured with the specified model and temperature.
   """
   llm = ChatGoogleGenerativeAI(
         model = model_name,
         temperature=temperature,
         api_key=api_key
   )
  
   return llm
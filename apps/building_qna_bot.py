from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env fil

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
out = StrOutputParser()

llm = ChatGoogleGenerativeAI(model= "gemini-3.5-flash-lite")
que = "who is the president of the united statesin 2024?"


chain = llm | out

result = chain.invoke(que)
print(result)

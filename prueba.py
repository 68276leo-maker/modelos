from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

# Cargar variables del archivo .env
load_dotenv()

# Obtener la clave API
api_key = os.getenv("OPENAI_API_KEY")

model = ChatOpenAI(model="gpt-4o-mini")

respuesta = model.invoke("¿Qué es LangChain?")
print(respuesta.content)
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema.output_parser import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

def crear_chain_parseo():
    """
    Crea y retorna un RunnableSequence para realizar un resumen
    y parsear el resultado a un string limpio.
    """
    
    # Inicializar el LLM
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)
    
    # 1. Definir el Prompt
    # Usamos un solo input_variable que será el texto a resumir
    prompt = PromptTemplate.from_template(
        "Eres un editor profesional. Resume el siguiente texto de forma clara y concisa en UNA SOLA ORACIÓN, sin añadir introducciones ni comentarios.\n\nTEXTO:\n{input}"
    )
    
    # 2. Definir el Parser
    # StrOutputParser simplemente convierte el resultado del LLM en un string (Message -> str)
    parser = StrOutputParser()
    
    # 3. Construir la Chain
    # Pipeline: Prompt -> LLM -> Parser
    chain = prompt | llm | parser
    
    return chain
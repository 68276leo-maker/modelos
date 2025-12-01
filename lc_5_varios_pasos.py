from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema.output_parser import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

def crear_chain_varios_pasos():
    """
    Crea una cadena secuencial usando LCEL (LangChain Expression Language).
    Flujo:
    1. Input Usuario -> Prompt Resumen -> LLM -> Parser (Texto Resumido)
    2. Texto Resumido -> Prompt Traducción -> LLM -> Parser (Texto Inglés)
    """
    
    # Inicializar Modelo
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

    # Paso 1: Resumir
    # Usamos {input} como variable estándar para cadenas secuenciales simples
    prompt_resumen = PromptTemplate.from_template(
        "Resume el siguiente texto de forma breve: {input}"
    )

    # Paso 2: Traducir
    # Toma el resultado del paso anterior (que entrará como {input})
    prompt_traduccion = PromptTemplate.from_template(
        "Traduce el siguiente resumen al inglés técnico: {input}"
    )
    
    # Parser para convertir mensajes de IA a texto limpio
    parser = StrOutputParser()

    # Construcción de la Cadena (Pipeline)
    # Nota: Agregamos un 'parser' en medio para asegurar que el output del primer LLM
    # llegue como texto puro al segundo prompt.
    chain = (
        prompt_resumen 
        | llm 
        | parser 
        | prompt_traduccion 
        | llm 
        | parser
    )
    
    return chain
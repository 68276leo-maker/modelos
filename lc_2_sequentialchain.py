from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain, SequentialChain
from dotenv import load_dotenv
import os

# Cargar variables de entorno
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

def crear_chain_sequential():
    """
    Crea una cadena secuencial que:
    1. Toma 'texto_original' y lo resume.
    2. Toma el resumen y el 'idioma_destino' (variable) y lo traduce.
    """
    
    # Modelo (Temperatura baja para traducciones precisas)
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)
    
    # --- ESLABÓN 1: RESUMEN ---
    prompt_resumen = PromptTemplate(
        input_variables=["texto_original"],
        template="Resume el siguiente texto de manera profesional y concisa:\n\n{texto_original}"
    )
    
    chain_resumen = LLMChain(
        llm=llm,
        prompt=prompt_resumen,
        output_key="resumen_intermedio" # Salida temporal
    )
    
    # --- ESLABÓN 2: TRADUCCIÓN ---
    # Aquí usamos el resumen del paso anterior + el idioma que elige el usuario
    prompt_traduccion = PromptTemplate(
        input_variables=["resumen_intermedio", "idioma_destino"],
        template="Traduce el siguiente resumen al idioma {idioma_destino}:\n\n{resumen_intermedio}"
    )
    
    chain_traduccion = LLMChain(
        llm=llm,
        prompt=prompt_traduccion,
        output_key="traduccion_final" # Salida final que busca la UI
    )
    
    # --- CADENA PRINCIPAL ---
    chain = SequentialChain(
        chains=[chain_resumen, chain_traduccion],
        input_variables=["texto_original", "idioma_destino"], # Lo que pide la UI
        output_variables=["traduccion_final"], # Lo que devuelve a la UI
        verbose=True
    )
    
    return chain
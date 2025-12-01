from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain, SequentialChain
from dotenv import load_dotenv
import os

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

def crear_chain_simplesequential():
    """
    Crea una cadena de 2 pasos donde el usuario define QUÉ hace cada paso.
    Inputs esperados: 'input' (tema), 'instruccion_1', 'instruccion_2'.
    """
    
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)
    
    # --- PASO 1: Ejecuta la Instrucción 1 sobre el Tema ---
    prompt_1 = PromptTemplate(
        input_variables=["instruccion_1", "input"],
        template="Realiza la siguiente tarea:\nOrden: {instruccion_1}\nSobre el tema: {input}"
    )
    
    chain_1 = LLMChain(
        llm=llm,
        prompt=prompt_1,
        output_key="resultado_1"
    )
    
    # --- PASO 2: Ejecuta la Instrucción 2 sobre el Resultado 1 ---
    prompt_2 = PromptTemplate(
        input_variables=["instruccion_2", "resultado_1"],
        template="Toma el siguiente texto y aplica esta orden: {instruccion_2}\n\nTexto previo: {resultado_1}"
    )
    
    chain_2 = LLMChain(
        llm=llm,
        prompt=prompt_2,
        output_key="resultado_final"
    )
    
    # --- CADENA TOTAL ---
    # Usamos SequentialChain para poder mapear las variables dinámicas
    chain = SequentialChain(
        chains=[chain_1, chain_2],
        input_variables=["input", "instruccion_1", "instruccion_2"],
        output_variables=["resultado_final"],
        verbose=True
    )
    
    return chain
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langchain.memory import ConversationBufferMemory
from dotenv import load_dotenv
import os

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

class ConversacionConMemoria:
    """
    Clase contenedora para gestionar el LLM, el Prompt y la Memoria
    de forma persistente durante la vida de la aplicación.
    """
    def __init__(self):
        # 1. Configurar Modelo
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)
        
        # 2. Configurar Prompt con placeholder para historial
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "Eres un asistente útil, amigable y con buena memoria."),
            ("placeholder", "{history}"), # Aquí LangChain inyectará el historial
            ("human", "{input}")
        ])
        
        # 3. Inicializar Memoria
        # return_messages=True es necesario para Chat Models
        self.memory = ConversationBufferMemory(return_messages=True)

    def invoke(self, inputs):
        """
        Simula el método invoke estándar, pero gestionando manual o
        automáticamente la inyección del historial.
        inputs: Diccionario con clave "input" (texto del usuario)
        """
        texto_usuario = inputs["input"]
        
        # A) Cargar historial actual
        history = self.memory.load_memory_variables({}).get("history", [])
        
        # B) Crear cadena temporal (LCEL)
        chain = self.prompt | self.llm
        
        # C) Invocar modelo pasando historial + input actual
        response = chain.invoke({"history": history, "input": texto_usuario})
        
        # D) Guardar el nuevo intercambio en la memoria
        self.memory.save_context({"input": texto_usuario}, {"output": response.content})
        
        # Retornar contenido limpio
        return response.content

def crear_chain_memoria():
    # Retornamos una instancia de la clase que gestiona su propia memoria
    return ConversacionConMemoria()
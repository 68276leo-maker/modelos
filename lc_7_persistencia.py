import os
import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langchain.memory import ConversationBufferMemory
from dotenv import load_dotenv

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

class ConversacionPersistente:
    """
    Gestiona un chat que guarda su historial en un archivo JSON local.
    Esto permite que la memoria sobreviva al reinicio de la aplicación.
    """
    def __init__(self):
        # Configuración del Modelo
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)
        
        # Prompt
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "Eres un asistente amable que recuerda toda la conversación anterior, incluso si se cierra el programa."),
            ("placeholder", "{history}"),
            ("human", "{input}")
        ])
        
        # Archivo de persistencia
        self.MEMORY_FILE = "memoria.json"
        
        # Inicializar memoria en RAM
        self.memory = ConversationBufferMemory(return_messages=True)
        
        # Cargar memoria del disco si existe
        self.cargar_memoria()

    def guardar_memoria(self):
        """Guarda el historial actual en el archivo JSON."""
        data = self.memory.load_memory_variables({})
        history_text = []
        
        # Serializamos los mensajes para poder guardarlos en JSON
        for msg in data.get("history", []):
            # Identificamos si es humano o IA
            tipo = "human" if msg.type == "human" else "ai"
            history_text.append({"type": tipo, "content": msg.content})
            
        with open(self.MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump({"history": history_text}, f, ensure_ascii=False, indent=2)

    def cargar_memoria(self):
        """Lee el archivo JSON y reconstruye el objeto de memoria."""
        if os.path.exists(self.MEMORY_FILE):
            try:
                with open(self.MEMORY_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for msg in data.get("history", []):
                        if msg["type"] == "human":
                            self.memory.chat_memory.add_user_message(msg["content"])
                        elif msg["type"] == "ai":
                            self.memory.chat_memory.add_ai_message(msg["content"])
            except Exception as e:
                print(f"Error al cargar memoria persistente: {e}")

    def invoke(self, inputs):
        """Ejecuta la cadena y guarda el resultado en disco."""
        texto_usuario = inputs["input"]
        
        # 1. Obtener historial
        history = self.memory.load_memory_variables({}).get("history", [])
        
        # 2. Ejecutar cadena
        chain = self.prompt | self.llm
        response = chain.invoke({"history": history, "input": texto_usuario})
        
        # 3. Guardar en memoria RAM
        self.memory.save_context({"input": texto_usuario}, {"output": response.content})
        
        # 4. Guardar en DISCO (Persistencia)
        self.guardar_memoria()
        
        return response.content
    
    def obtener_historial_texto(self):
        """Método auxiliar para mostrar el historial previo al iniciar la UI."""
        history = self.memory.load_memory_variables({}).get("history", [])
        texto_formateado = ""
        for msg in history:
            role = "Tú" if msg.type == "human" else "IA"
            texto_formateado += f"<b>{role}:</b> {msg.content}<br>"
        if texto_formateado:
            texto_formateado += "<hr><i>-- Sesión anterior recuperada --</i><br>"
        return texto_formateado

def crear_chain_persistencia():
    return ConversacionPersistente()
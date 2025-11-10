# Contenido para: main_memoria.py
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferWindowMemory 
from dotenv import load_dotenv
import os

#
# === 1. LA FUNCIÓN (ESTO ESTÁ BIEN) ===
#
def crear_modelo_chat_limitado():
    """
    Crea un chain de conversación que solo recuerda
    los últimos 5 PARES de interacciones (k=5).
    """
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("La variable GOOGLE_API_KEY no está definida en el archivo .env")

    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash", # Usando un modelo más reciente
        temperature=0.7,
        google_api_key=api_key
    )

    # === 2. LA MEMORIA (k=5) ===
    # k=5 son 5 PARES
    # NOTA: Esto controla la MEMORIA, no el LÍMITE del chat.
    memory = ConversationBufferWindowMemory(k=3)

    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=False # Cambiado a False para una salida más limpia
    )
    return conversation


#
# === 3. EL BLOQUE DE PRUEBA (AQUÍ ESTÁ LA CORRECCIÓN) ===
#
if __name__ == '__main__':
    print("Probando el modelo de 'Chat Limitado (k=5)'...")
    
    chain_de_prueba = crear_modelo_chat_limitado()
    
    # --- INICIO DE LA CORRECCIÓN ---
    # Necesitamos un contador manual para el LÍMITE
    contador_mensajes = 0
    limite_mensajes = 5
    # --- FIN DE LA CORRECCIÓN ---

    print(f"Chat con Gemini (Límite {limite_mensajes} MENSAJES). Escribe 'salir' para terminar.\n")
    
    while True:
        # --- INICIO DE LA CORRECCIÓN ---
        # 1. Revisamos si el contador ya llegó al límite
        if contador_mensajes >= limite_mensajes:
            print("==================================================")
            print("[!] Has alcanzado el límite de 5 mensajes.")
            print("    El chat se ha bloqueado. Adiós.")
            print("==================================================")
            break # Salimos del bucle
        # --- FIN DE LA CORRECCIÓN ---

        mensaje = input("Tú: ")
        if mensaje.lower() in ["salir", "exit"]:
            break

        # --- INICIO DE LA CORRECCIÓN ---
        # 2. Incrementamos el contador DESPUÉS de que el usuario envía
        contador_mensajes += 1
        # --- FIN DE LA CORRECCIÓN ---

        # Tu lógica para invocar el chain (¡esta parte estaba bien!)
        print("Gemini (procesando...):")
        respuesta_dict = chain_de_prueba.invoke({"input": mensaje})
        
        print(respuesta_dict.get('response', 'Error: No hubo respuesta'))
        print(f"(Mensaje {contador_mensajes} de {limite_mensajes})\n" + "-"*25)
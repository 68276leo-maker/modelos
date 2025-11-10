from groq import Groq
from dotenv import load_dotenv
import os

class ModeloGroq:
    def __init__(self):
        load_dotenv()
        self.cliente = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def modeloSimple(self):
        respuesta = self.cliente.chat.completions.create(
            model='llama-3.1-8b-instant',
            messages=[{'role': 'user', 'content': 'Crea un resumen de la película Gigantes de Acero'}]
        )
        print(respuesta.choices[0].message.content)

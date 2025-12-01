from PyQt5 import QtWidgets, uic
import sys
from .load_ventana_modelos_LangChain import LoadVentanaLangChain
from .load_ventana_modelos_basicos import Load_ventana_modelos_basicos
from main import crear_modelo_simple
from main_historial import crear_modelo_historial
from main_memoria import crear_modelo_chat_limitado
from lc_1_llmchain import crear_chain_llmchain
from lc_2_sequentialchain import crear_chain_sequential 
from lc_3_simplesequentialchain import crear_chain_simplesequential
from lc_4_parseo import crear_chain_parseo
from lc_5_varios_pasos import crear_chain_varios_pasos
from lc_6_memoria import crear_chain_memoria
from lc_7_persistencia import crear_chain_persistencia
from lc_8_rag import crear_chain_rag

class Load_ventana_principal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # Ajusta la ruta si es necesario (ej: "interfaces/ventana_principal.ui")
        uic.loadUi("interfaces/ventana_principal.ui", self)
        self.showMaximized()

        print("--- INICIANDO CARGA DE MODELOS ---")
        
        # 1. Cargar Modelos Básicos
        print("Cargando modelos básicos...")
        self.modelo_simple_cargado = crear_modelo_simple()
        self.modelo_historial_cargado = crear_modelo_historial()
        self.modelo_chat_cargado = crear_modelo_chat_limitado()
        
        # 2. Cargar Modelos LangChain (Del 1 al 8)
        print("Cargando motores LangChain (esto puede tardar unos segundos)...")
        
        # Motor 1
        self.lc_chain_1 = crear_chain_llmchain()
        
        # Motor 2
        self.lc_chain_2 = crear_chain_sequential()
        
        # Motor 3
        self.lc_chain_3 = crear_chain_simplesequential()
        
        # Motor 4
        self.lc_chain_4 = crear_chain_parseo()
        
        # Motor 5
        self.lc_chain_5 = crear_chain_varios_pasos()
        
        # Motor 6
        self.lc_chain_6 = crear_chain_memoria()
        
        # Motor 7
        self.lc_chain_7 = crear_chain_persistencia()
        
        # Motor 8 (Puede ser None si falta el PDF)
        self.lc_chain_8 = crear_chain_rag()
        if self.lc_chain_8 is None:
            print("AVISO: El Motor 8 (RAG) no se cargó (¿falta 'documentos/fuente.pdf'?). El resto funcionará bien.")
        
        print("¡Todos los modelos han sido cargados exitosamente!")

        # Conectamos las acciones del menú
        self.actionBasicos.triggered.connect(self.abrirVentanaBasico)
        self.actionLangChain.triggered.connect(self.abrirVentanaLangchain)
        self.actionSalir.triggered.connect(self.cerrarVentana)
    
    def abrirVentanaBasico(self):
        self.basicos = Load_ventana_modelos_basicos(
            modelo_simple=self.modelo_simple_cargado,
            modelo_memoria=self.modelo_historial_cargado,
            modelo_chat=self.modelo_chat_cargado
        )
        self.basicos.exec_()
    
    
    def abrirVentanaLangchain(self):
        # Aquí pasamos los 8 motores cargados a la ventana
        self.LangChain = LoadVentanaLangChain(
            chain_1=self.lc_chain_1,
            chain_2=self.lc_chain_2,
            chain_3=self.lc_chain_3,
            chain_4=self.lc_chain_4,
            chain_5=self.lc_chain_5,
            chain_6=self.lc_chain_6,
            chain_7=self.lc_chain_7,
            chain_8=self.lc_chain_8
        )
        self.LangChain.exec_()

    def cerrarVentana(self):
        self.close()
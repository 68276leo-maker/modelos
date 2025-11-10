from PyQt5 import QtWidgets,uic

from .load_ventana_modelos_basicos import Load_ventana_modelos_basicos
from .load_ventana_modelos_LangChain import LoadVentanaLangChain

from main import crear_modelo_simple
from main_historial import crear_modelo_historial
from main_memoria import crear_modelo_chat_limitado

from lc_1_llmchain import crear_chain_llmchain

class Load_ventana_principal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("interfaces/ventana_principal.ui",self)
        self.showMaximized()

        print("Cargando modelos... (Esto puede tardar un momento)")
        
        self.modelo_simple_cargado = crear_modelo_simple()
        self.modelo_historial_cargado = crear_modelo_historial()
        self.modelo_chat_cargado = crear_modelo_chat_limitado()
        
        self.lc_chain_1 = crear_chain_llmchain()
        
        print("¡Modelos cargados y listos!")

        # Conectamos las acciones del menú
        self.actionBasicos.triggered.connect(self.abrirVentanaBasico)
        self.actionLangChain.triggered.connect(self.abrirVentanaLangchain)
        self.actionSalir.triggered.connect(self.cerrarVentana)
    
    def abrirVentanaBasico(self):
        # Esto ya está 100% funcional
        self.basicos = Load_ventana_modelos_basicos(
            modelo_simple=self.modelo_simple_cargado,
            modelo_memoria=self.modelo_historial_cargado,
            modelo_chat=self.modelo_chat_cargado
        )
        self.basicos.exec_()
    
    
    def abrirVentanaLangchain(self):
        self.LangChain = LoadVentanaLangChain(
            chain_1=self.lc_chain_1,
            chain_2=None,
            chain_3=None,
            chain_4=None,
            chain_5=None,
            chain_6=None,
            chain_7=None,
            chain_8=None
        )
        self.LangChain.exec_()

    def cerrarVentana(self):
        self.close()
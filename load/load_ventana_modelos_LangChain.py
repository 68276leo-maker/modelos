from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtCore import QPropertyAnimation, QEasingCurve

class LoadVentanaLangChain(QtWidgets.QDialog):
    
    def __init__(self, 
                 chain_1, chain_2, chain_3, chain_4, 
                 chain_5, chain_6, chain_7, chain_8, 
                 parent=None):
        
        super().__init__(parent)
        # Ajusta la ruta si tu estructura es diferente
        uic.loadUi("interfaces/ventana_modelos_LangChain.ui", self)
        
        # Guardamos los motores
        self.chain_1 = chain_1
        self.chain_2 = chain_2
        self.chain_3 = chain_3
        self.chain_4 = chain_4
        self.chain_5 = chain_5
        self.chain_6 = chain_6
        self.chain_7 = chain_7
        self.chain_8 = chain_8
        
        # --- CONFIGURACIÓN VENTANA ---
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)
        self.boton_salir.clicked.connect(self.close)
        self.frame_superior.mouseMoveEvent = self.mover_ventana
        
        # --- MENÚ LATERAL ---
        self.boton_menu.clicked.connect(self.mover_menu)
        self.ancho_menu_visible = 200 
        self.frame_lateral.setMaximumWidth(0) 

        # --- CONFIGURACIÓN VISUAL PÁGINAS (Títulos y Placeholders) ---
        
        # Pág 4: Parseo
        self.l4.setText("Página 4: Parseo (Output Limpio)")
        self.l4.setStyleSheet("font-weight: bold; font-size: 16px; color: #0078d7;")
        self.input_lc_4.setPlaceholderText("Texto a resumir en una frase...")
        self.btn_enviar_lc_4.setText("Resumir")
        self.output_lc_4.setReadOnly(True)

        # Pág 5: Varios Pasos
        self.l5.setText("Página 5: Multi-paso (Resumen -> Traducción Inglés)")
        self.l5.setStyleSheet("font-weight: bold; font-size: 16px; color: #0078d7;")
        self.input_lc_5.setPlaceholderText("Introduce texto largo en español...")
        self.btn_enviar_lc_5.setText("Ejecutar Secuencia")
        self.output_lc_5.setPlaceholderText("Resultado traducido...")
        self.output_lc_5.setReadOnly(True)

        # Pág 6: Chat RAM
        self.l6.setText("Página 6: Chatbot (Memoria RAM)")
        self.l6.setStyleSheet("font-weight: bold; font-size: 16px; color: #0078d7;")
        self.input_lc_6.setPlaceholderText("Habla con la IA...")
        self.btn_enviar_lc_6.setText("Enviar")
        self.output_lc_6.setReadOnly(True)

        # Pág 7: Chat Disco
        self.l7.setText("Página 7: Persistencia (Memoria en Disco)")
        self.l7.setStyleSheet("font-weight: bold; font-size: 16px; color: #0078d7;")
        self.input_lc_7.setPlaceholderText("Escribe y cierra la app para probar...")
        self.btn_enviar_lc_7.setText("Enviar")
        self.output_lc_7.setReadOnly(True)
        # Cargar historial previo visualmente
        if self.chain_7:
            try:
                self.output_lc_7.setText(self.chain_7.obtener_historial_texto())
            except: pass

        # Pág 8: RAG (PDF)
        self.l8.setText("Página 8: RAG (Chat con PDF 'fuente.pdf')")
        self.l8.setStyleSheet("font-weight: bold; font-size: 16px; color: #0078d7;")
        self.input_lc_8.setPlaceholderText("Haz una pregunta sobre el documento...")
        self.btn_enviar_lc_8.setText("Consultar Documento")
        self.output_lc_8.setPlaceholderText("La respuesta basada en el PDF aparecerá aquí...")
        self.output_lc_8.setReadOnly(True)


        # --- NAVEGACIÓN (StackedWidget) ---
        self.btn_lc_1.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_1))
        self.btn_lc_2.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_2))
        self.btn_lc_3.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_3))
        self.btn_lc_4.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_4))
        self.btn_lc_5.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_5))
        self.btn_lc_6.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_6))
        self.btn_lc_7.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_7))
        self.btn_lc_8.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_8))
        
        # --- CONEXIONES LÓGICA (Botones Enviar) ---
        self.btn_enviar_lc_1.clicked.connect(self.logica_enviar_lc_1)
        self.btn_enviar_lc_2.clicked.connect(self.logica_enviar_lc_2)
        self.btn_enviar_lc_3.clicked.connect(self.logica_enviar_lc_3)
        self.btn_enviar_lc_4.clicked.connect(self.logica_enviar_lc_4)
        self.btn_enviar_lc_5.clicked.connect(self.logica_enviar_lc_5)
        self.btn_enviar_lc_6.clicked.connect(self.logica_enviar_lc_6)
        self.btn_enviar_lc_7.clicked.connect(self.logica_enviar_lc_7)
        self.btn_enviar_lc_8.clicked.connect(self.logica_enviar_lc_8)


    # --- ANIMACIÓN MENÚ ---
    def mover_menu(self):
        width = self.frame_lateral.maximumWidth()
        extender = self.ancho_menu_visible if width == 0 else 0
        self.boton_menu.setText("Ocultar" if width == 0 else "Menú")
        self.animacion = QtCore.QPropertyAnimation(self.frame_lateral, b'maximumWidth')
        self.animacion.setDuration(300)
        self.animacion.setStartValue(width)
        self.animacion.setEndValue(extender)
        self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
        self.animacion.start()

    # --- MOVER VENTANA ---
    def mousePressEvent(self, event):
        self.clickPosition = event.globalPos()
        
    def mover_ventana(self, event):
        if not self.isMaximized():     
            if event.buttons() == QtCore.Qt.LeftButton:
                self.move(self.pos() + event.globalPos() - self.clickPosition)
                self.clickPosition = event.globalPos()
                event.accept()

    # ==========================================
    #           LÓGICA DE LOS MOTORES
    # ==========================================

    # 1. LLMChain
    def logica_enviar_lc_1(self):
        if not self.chain_1: return
        ctx, tema = self.input_contexto_lc_1.text(), self.input_lc_1.text()
        if not ctx or not tema: return
        self.output_lc_1.setText("Procesando...")
        self.output_lc_1.repaint()
        try:
            self.output_lc_1.setText(self.chain_1.invoke({"contexto": ctx, "tema": tema}).content)
        except Exception as e: self.output_lc_1.setText(f"Error: {e}")

    # 2. SequentialChain
    def logica_enviar_lc_2(self):
        if not self.chain_2: return
        idioma, texto = self.input_idioma_lc_2.text(), self.input_lc_2.text()
        if not idioma or not texto: return
        self.output_lc_2.setText(f"Procesando...")
        self.output_lc_2.repaint()
        try:
            res = self.chain_2.invoke({"texto_original": texto, "idioma_destino": idioma})
            self.output_lc_2.setText(f"RESULTADO:\n{res['traduccion_final']}")
        except Exception as e: self.output_lc_2.setText(f"Error: {e}")

    # 3. SimpleSequentialChain (Ahora usando SequentialChain interna)
    def logica_enviar_lc_3(self):
        if not self.chain_3: return
        o1, o2, tema = self.input_instruccion_1_lc_3.text(), self.input_instruccion_2_lc_3.text(), self.input_lc_3.text()
        if not o1 or not o2 or not tema: return
        self.output_lc_3.setText("Procesando...")
        self.output_lc_3.repaint()
        try:
            # Ahora devuelve un diccionario
            res = self.chain_3.invoke({"instruccion_1": o1, "instruccion_2": o2, "input": tema})
            # CAMBIO AQUÍ: Accedemos a la clave 'resultado_final'
            self.output_lc_3.setText(f"RESULTADO:\n{res['resultado_final']}")
        except Exception as e: self.output_lc_3.setText(f"Error: {e}")

    # 4. Parseo
    def logica_enviar_lc_4(self):
        if not self.chain_4: return
        txt = self.input_lc_4.text()
        if not txt: return
        self.output_lc_4.setText("Procesando...")
        self.output_lc_4.repaint()
        try:
            self.output_lc_4.setText(self.chain_4.invoke({"input": txt}))
        except Exception as e: self.output_lc_4.setText(f"Error: {e}")

    # 5. Varios Pasos
    def logica_enviar_lc_5(self):
        if not self.chain_5: return
        txt = self.input_lc_5.text()
        if not txt: return
        self.output_lc_5.setText("Procesando etapas...")
        self.output_lc_5.repaint()
        try:
            res = self.chain_5.invoke({"input": txt})
            self.output_lc_5.setText(f"ENGLISH SUMMARY:\n\n{res}")
        except Exception as e: self.output_lc_5.setText(f"Error: {e}")

    # 6. Memoria
    def logica_enviar_lc_6(self):
        if not self.chain_6: return
        mensaje = self.input_lc_6.text()
        if not mensaje: return
        self.input_lc_6.clear()
        self.output_lc_6.append(f"<b>Tú:</b> {mensaje}")
        self.output_lc_6.repaint()
        try:
            respuesta = self.chain_6.invoke({"input": mensaje})
            self.output_lc_6.append(f"<b>IA:</b> {respuesta}")
            self.output_lc_6.append("-" * 30)
        except Exception as e: self.output_lc_6.append(f"<i>Error: {e}</i>")

    # 7. Persistencia
    def logica_enviar_lc_7(self):
        if not self.chain_7: return
        mensaje = self.input_lc_7.text()
        if not mensaje: return
        self.input_lc_7.clear()
        self.output_lc_7.append(f"<b>Tú:</b> {mensaje}")
        self.output_lc_7.repaint()
        try:
            respuesta = self.chain_7.invoke({"input": mensaje})
            self.output_lc_7.append(f"<b>IA:</b> {respuesta}")
            self.output_lc_7.append("-" * 30)
        except Exception as e: self.output_lc_7.append(f"<i>Error: {e}</i>")

    # --- MOTOR 8: RAG (Chat con PDF) ---
    def logica_enviar_lc_8(self):
        if not self.chain_8:
            self.output_lc_8.setText("Error: Motor RAG no disponible.\nVerifica que 'documentos/fuente.pdf' exista.")
            return
        pregunta = self.input_lc_8.text()
        if not pregunta: return
        self.output_lc_8.setText("Analizando documento y buscando respuesta...")
        self.output_lc_8.repaint()
        try:
            respuesta = self.chain_8.invoke(pregunta)
            texto_respuesta = respuesta.content if hasattr(respuesta, 'content') else str(respuesta)
            self.output_lc_8.setText(f"PREGUNTA: {pregunta}\n\nRESPUESTA DEL DOCUMENTO:\n{texto_respuesta}")
        except Exception as e:
            self.output_lc_8.setText(f"Error al consultar documento: {e}")
    
    def mover_menu(self):
        width = self.frame_lateral.width()
        
        if width == 0:
            # Si está oculto (ancho 0), lo extendemos a 200
            extender = 200
            self.boton_menu.setText("Menú")
        else:
            # Si está visible (ancho 200), lo ocultamos (ancho 0)
            extender = 0
            self.boton_menu.setText("") # (Tu lógica de borrar texto)
            
        # Animación para el frame lateral
        self.animacion = QtCore.QPropertyAnimation(self.frame_lateral, b'minimumWidth')
        self.animacion.setDuration(300)
        self.animacion.setStartValue(width)
        self.animacion.setEndValue(extender)
        self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
        self.animacion.start()
        
        # Animación para el botón (si también quieres animarlo)
        # (Nota: Animar el botón puede ser raro, quizás quieras quitar esto)
        self.animacionb = QPropertyAnimation(self.boton_menu, b'minimumWidth')
        self.animacionb.setDuration(300)
        self.animacionb.setStartValue(width) # (Debería ser el ancho del botón, no del frame)
        self.animacionb.setEndValue(extender)
        self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
        self.animacionb.start()
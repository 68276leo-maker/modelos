import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

# Cargar variables
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

def crear_chain_rag():
    """
    Versión idéntica a 8_rag.py pero adaptada como función
    y con rutas absolutas para funcionar dentro de la GUI.
    """
    
    # 1. SOLUCIÓN DE RUTA (Indispensable para que funcione desde la GUI)
    # Busca la carpeta donde está ESTE archivo script
    ruta_proyecto = os.path.dirname(os.path.abspath(__file__))
    
    # Construye las rutas completas
    pdf_path = os.path.join(ruta_proyecto, "documentos", "fuente.pdf")
    index_path = os.path.join(ruta_proyecto, "faiss_local_index")
    
    print(f"DEBUG: Buscando PDF en: {pdf_path}")
    
    # Validación de archivo
    if not os.path.exists(pdf_path) and not os.path.exists(index_path):
        print("ERROR: No se encuentra el archivo fuente.pdf ni el índice.")
        return None

    try:
        # 2. EMBEDDINGS (Igual que tu archivo 8_rag.py)
        print("Cargando Embeddings (HuggingFace)...")
        embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

        vectorstore = None

        # 3. LÓGICA DE ÍNDICE (Igual que tu archivo 8_rag.py)
        if os.path.exists(index_path):
            print("Cargando índice FAISS existente...")
            # Allow dangerous deserialization es necesario en versiones nuevas
            vectorstore = FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)
        else:
            print("Creando índice FAISS nuevo...")
            loader = PyPDFLoader(pdf_path)
            pages = loader.load()
            
            splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
            docs = splitter.split_documents(pages)
            
            vectorstore = FAISS.from_documents(docs, embedding=embeddings)
            vectorstore.save_local(index_path)

        if not vectorstore:
            return None

        # 4. MODELO Y CADENA (Igual que tu archivo 8_rag.py)
        retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5)

        template = """
        Usa el siguiente contexto para responder la pregunta del usuario.
        Si no hay suficiente información, responde: "No tengo información suficiente en el documento."

        Contexto:
        {context}

        Pregunta:
        {question}
        """
        prompt = ChatPromptTemplate.from_template(template)

        rag_chain = (
            {"context": retriever, "question": RunnablePassthrough()}
            | prompt
            | llm
        )
        
        return rag_chain

    except Exception as e:
        print(f"Error en RAG: {e}")
        # Si falla, retornamos None para que la app siga funcionando con los otros 7
        return None
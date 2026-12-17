import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
CHAT_CONTAINER_HEIGHT = 480

DEMO_MESSAGES = {
    "es": [
        {
            "role": "user",
            "content": "Hola, ¿qué puedes hacer en este chatbot?",
        },
        {
            "role": "assistant",
            "content": (
                "¡Hola! Soy un asistente conectado a la API de Gemini. Puedo ayudarte "
                "a responder preguntas, redactar textos, resumir información o resolver "
                "dudas técnicas usando los parámetros configurados en la barra lateral."
            ),
        },
        {
            "role": "user",
            "content": "¿Cómo configuro el proyecto para usarlo con mi propia API key?",
        },
        {
            "role": "assistant",
            "content": (
                "Clona o descarga este repositorio, copia `.env.example` como `.env`, "
                "agrega tu `GEMINI_API_KEY` y ejecuta `streamlit run app.py` en tu entorno local."
            ),
        },
    ],
    "en": [
        {
            "role": "user",
            "content": "Hi, what can you do in this chatbot?",
        },
        {
            "role": "assistant",
            "content": (
                "Hello! I am an assistant connected to the Gemini API. I can help you "
                "answer questions, draft texts, summarize information, or solve "
                "technical doubts using the parameters configured in the sidebar."
            ),
        },
        {
            "role": "user",
            "content": "How do I configure the project to use it with my own API key?",
        },
        {
            "role": "assistant",
            "content": (
                "Clone or download this repository, copy `.env.example` as `.env`, "
                "add your `GEMINI_API_KEY`, and run `streamlit run app.py` in your local environment."
            ),
        },
    ],
}

TEXTS = {
    "es": {
        "title": "Chatbot con Gemini",
        "caption": "Aplicación conectada a la API de Gemini mediante variables de entorno (`.env`).",
        "lang_button": "🌐 English",
        "sidebar_header": "Parámetros del Modelo",
        "temp_label": "Temperatura (creatividad)",
        "top_p_label": "Top-P (Nucleus Sampling)",
        "max_tokens_label": "Máximo de tokens de salida",
        "sys_inst_label": "Instrucción del sistema (System Prompt)",
        "sys_inst_default": "Eres un asistente útil, claro y conciso.",
        "active_model": "Modelo activo",
        "param_status": "Estado de parámetros: **Activos**",
        "clear_button": "Limpiar conversación",
        "demo_info": (
            "Estás viendo una **demostración de solo lectura** en Streamlit Cloud porque "
            "no hay una API key activa configurada. Para usar el chat de forma interactiva, "
            "descarga o clona el proyecto y configura un archivo `.env` con tu propia "
            "`GEMINI_API_KEY` (puedes usar `.env.example` como plantilla). "
            "En local también puedes adjuntar imágenes y PDF."
        ),
        "demo_chat_input": "Modo demostración (solo lectura): configura tu .env en local para chatear",
        "missing_key_error": (
            "No se encontró la variable `GEMINI_API_KEY`. Crea un archivo `.env` en "
            "la raíz del proyecto basado en `.env.example` con `GEMINI_API_KEY=tu_clave_aqui` "
            "y recarga la aplicación."
        ),
        "chat_input": "Escribe tu mensaje aquí...",
        "spinner": "Pensando...",
        "empty_reply": "No se recibió texto en la respuesta.",
        "file_too_big": "El archivo supera los 10 MB.",
        "api_error": "Error al consultar la API de Gemini",
    },
    "en": {
        "title": "Gemini Chatbot",
        "caption": "Application connected to the Gemini API via environment variables (`.env`).",
        "lang_button": "🌐 Español",
        "sidebar_header": "Model Parameters",
        "temp_label": "Temperature (creativity)",
        "top_p_label": "Top-P (Nucleus Sampling)",
        "max_tokens_label": "Max output tokens",
        "sys_inst_label": "System Instruction (System Prompt)",
        "sys_inst_default": "You are a helpful, clear, and concise assistant.",
        "active_model": "Active model",
        "param_status": "Parameter status: **Active**",
        "clear_button": "Clear conversation",
        "demo_info": (
            "You are viewing a **read-only demo** on Streamlit Cloud because "
            "there is no active API key configured. To use the chat interactively, "
            "download or clone the project and configure a `.env` file with your own "
            "`GEMINI_API_KEY` (you can use `.env.example` as a template). "
            "Running locally, you can also attach images and PDFs."
        ),
        "demo_chat_input": "Demo mode (read-only): configure your local .env to chat",
        "missing_key_error": (
            "The `GEMINI_API_KEY` variable was not found. Create a `.env` file in "
            "the project root based on `.env.example` with `GEMINI_API_KEY=your_key_here` "
            "and reload the application."
        ),
        "chat_input": "Type your message here...",
        "spinner": "Thinking...",
        "empty_reply": "No text was received in the response.",
        "file_too_big": "The file is larger than 10 MB.",
        "api_error": "Error querying the Gemini API",
    },
}


def obtener_api_key() -> str | None:
    """Obtiene la API key desde variables de entorno locales o st.secrets."""
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if api_key:
        return api_key

    try:
        secret_key = st.secrets.get("GEMINI_API_KEY", "")
        if isinstance(secret_key, str) and secret_key.strip():
            return secret_key.strip()
    except Exception:
        pass

    return None


def esta_en_streamlit_cloud() -> bool:
    """Detecta si la aplicación se ejecuta en Streamlit Cloud."""
    cloud_env_vars = (
        "STREAMLIT_SHARING_MODE",
        "STREAMLIT_CLOUD",
        "STREAMLIT_RUNTIME_ENV",
    )
    if any(os.getenv(var) for var in cloud_env_vars):
        return True

    home_dir = os.getenv("HOME", "")
    if home_dir.startswith(("/home/appuser", "/home/adminuser")):
        return True

    if "/mount/src" in os.getcwd():
        return True

    try:
        return len(st.secrets) > 0
    except Exception:
        return False


def inyectar_estilos_chat() -> None:
    """Aplica estilos CSS para alinear burbujas (usuario derecha, IA izquierda)."""
    st.markdown(
        """
        <style>
        [data-testid="stChatMessage"] {
            width: fit-content;
            max-width: 82%;
            border-radius: 14px;
            padding: 0.75rem 1rem;
            margin-bottom: 0.65rem;
        }

        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]),
        [data-testid="stChatMessage"]:has([aria-label*="user" i]) {
            margin-left: auto;
            margin-right: 0;
            flex-direction: row-reverse;
            background-color: #1f3a5f;
            border: 1px solid #2e5282;
        }

        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"],
        [data-testid="stChatMessage"]:has([aria-label*="user" i]) [data-testid="stChatMessageContent"] {
            text-align: left;
        }

        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]),
        [data-testid="stChatMessage"]:has([aria-label*="assistant" i]) {
            margin-right: auto;
            margin-left: 0;
            background-color: #1e222b;
            border: 1px solid #303642;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def construir_config_generacion(
    temperatura: float,
    top_p: float,
    max_tokens: int,
    system_instruction: str,
) -> types.GenerateContentConfig:
    """Construye la configuración de generación de Gemini con los controles del sidebar."""
    instruccion = system_instruction.strip() or None
    return types.GenerateContentConfig(
        temperature=temperatura,
        top_p=top_p,
        max_output_tokens=int(max_tokens),
        system_instruction=instruccion,
    )


def renderizar_mensajes(mensajes: list[dict[str, str]], contenedor) -> None:
    """Renderiza el historial de mensajes dentro del contenedor con scroll."""
    with contenedor:
        for message in mensajes:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                if message.get("image"):
                    st.image(message["image"], width=250)


@st.cache_resource
def obtener_cliente_gemini(api_key: str) -> genai.Client:
    """Inicializa y cachea el cliente de Gemini."""
    return genai.Client(api_key=api_key)


st.set_page_config(
    page_title="Chatbot con Gemini",
    layout="centered",
)

if "lang" not in st.session_state:
    st.session_state.lang = "es"

lang = st.session_state.lang
t = TEXTS[lang]

inyectar_estilos_chat()

col_title, col_lang = st.columns([0.78, 0.22], vertical_alignment="center")
with col_title:
    st.title(t["title"])
with col_lang:
    if st.button(t["lang_button"], use_container_width=True):
        st.session_state.lang = "en" if lang == "es" else "es"
        st.rerun()

st.caption(t["caption"])

api_key = obtener_api_key()
en_cloud = esta_en_streamlit_cloud()
modo_demo = (not api_key) and en_cloud

with st.sidebar:
    st.header(t["sidebar_header"])

    temperatura = st.slider(t["temp_label"], 0.0, 2.0, 0.7, 0.1)
    top_p = st.slider(t["top_p_label"], 0.0, 1.0, 0.95, 0.05)
    max_tokens = st.number_input(t["max_tokens_label"], 64, 8192, 1024, 64)
    system_instruction = st.text_area(
        t["sys_inst_label"],
        value=t["sys_inst_default"],
        height=100,
    )

    st.caption(f"{t['active_model']}: `{GEMINI_MODEL}`")
    st.caption(t["param_status"])

    if st.button(t["clear_button"], use_container_width=True, disabled=modo_demo):
        st.session_state.messages = []
        st.session_state.pop("gemini_chat", None)
        st.rerun()

if modo_demo:
    st.info(t["demo_info"])
    chat_container = st.container(height=CHAT_CONTAINER_HEIGHT, border=True)
    renderizar_mensajes(DEMO_MESSAGES[lang], chat_container)
    st.chat_input(
        t["demo_chat_input"],
        disabled=True,
    )
    st.stop()

if not api_key:
    st.error(t["missing_key_error"])
    st.stop()

client = obtener_cliente_gemini(api_key)
generation_config = construir_config_generacion(
    temperatura=temperatura,
    top_p=top_p,
    max_tokens=int(max_tokens),
    system_instruction=system_instruction,
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "gemini_chat" not in st.session_state:
    st.session_state.gemini_chat = client.chats.create(
        model=GEMINI_MODEL,
        config=generation_config,
    )

chat_container = st.container(height=CHAT_CONTAINER_HEIGHT, border=True)
renderizar_mensajes(st.session_state.messages, chat_container)

if prompt := st.chat_input(
    t["chat_input"], accept_file=True, file_type=["png", "jpg", "jpeg", "pdf"]
):
    texto = prompt.text
    partes = [texto] if texto else []
    mensaje = {"role": "user", "content": texto}

    if prompt.files:
        archivo = prompt.files[0]
        if archivo.size > 10 * 1024 * 1024:
            st.error(t["file_too_big"])
            st.stop()
        datos = archivo.getvalue()
        partes.append(types.Part.from_bytes(data=datos, mime_type=archivo.type))
        mensaje["content"] = f"{texto}\n\n📎 {archivo.name}"
        if archivo.type.startswith("image/"):
            mensaje["image"] = datos

    st.session_state.messages.append(mensaje)
    renderizar_mensajes([mensaje], chat_container)
    with chat_container:
        with st.chat_message("assistant"):
            with st.spinner(t["spinner"]):
                try:
                    response = st.session_state.gemini_chat.send_message(
                        partes, config=generation_config
                    )
                    reply = response.text or t["empty_reply"]
                    st.markdown(reply)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": reply}
                    )
                except Exception as e:
                    st.error(f"{t['api_error']}: {e}")

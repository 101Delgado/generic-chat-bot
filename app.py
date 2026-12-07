import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
CHAT_CONTAINER_HEIGHT = 480

DEMO_MESSAGES = [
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
]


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


@st.cache_resource
def obtener_cliente_gemini(api_key: str) -> genai.Client:
    """Inicializa y cachea el cliente de Gemini."""
    return genai.Client(api_key=api_key)


st.set_page_config(
    page_title="Chatbot con Gemini",
    layout="centered",
)

inyectar_estilos_chat()

st.title("Chatbot con Gemini")
st.caption("Aplicación conectada a la API de Gemini mediante variables de entorno (`.env`).")

api_key = obtener_api_key()
en_cloud = esta_en_streamlit_cloud()
modo_demo = (not api_key) and en_cloud

with st.sidebar:
    st.header("Parámetros del Modelo")

    temperatura = st.slider("Temperatura (creatividad)", 0.0, 2.0, 0.7, 0.1)
    top_p = st.slider("Top-P (Nucleus Sampling)", 0.0, 1.0, 0.95, 0.05)
    max_tokens = st.number_input("Máximo de tokens de salida", 64, 8192, 1024, 64)
    system_instruction = st.text_area(
        "Instrucción del sistema (System Prompt)",
        value="Eres un asistente útil, claro y conciso.",
        height=100,
    )

    st.caption(f"Modelo activo: `{GEMINI_MODEL}`")
    st.caption("Estado de parámetros: **Activos**")

    if st.button("Limpiar conversación", use_container_width=True, disabled=modo_demo):
        st.session_state.messages = []
        st.session_state.pop("gemini_chat", None)
        st.rerun()

if modo_demo:
    st.info(
        "Estás viendo una **demostración de solo lectura** en Streamlit Cloud porque "
        "no hay una API key activa configurada. Para usar el chat de forma interactiva, "
        "descarga o clona el proyecto y configura un archivo `.env` con tu propia "
        "`GEMINI_API_KEY` (puedes usar `.env.example` como plantilla)."
    )
    chat_container = st.container(height=CHAT_CONTAINER_HEIGHT, border=True)
    renderizar_mensajes(DEMO_MESSAGES, chat_container)
    st.chat_input(
        "Modo demostración (solo lectura): configura tu .env en local para chatear",
        disabled=True,
    )
    st.stop()

if not api_key:
    st.error(
        "No se encontró la variable `GEMINI_API_KEY`. Crea un archivo `.env` en "
        "la raíz del proyecto basado en `.env.example` con `GEMINI_API_KEY=tu_clave_aqui` "
        "y recarga la aplicación."
    )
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

if prompt := st.chat_input("Escribe tu mensaje aquí..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with chat_container:
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Pensando..."):
                try:
                    response = st.session_state.gemini_chat.send_message(
                        prompt,
                        config=generation_config,
                    )
                    reply = response.text or "No se recibió texto en la respuesta."
                    st.markdown(reply)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": reply}
                    )
                except Exception as e:
                    st.error(f"Error al consultar la API de Gemini: {e}")

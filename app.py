import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

st.set_page_config(
    page_title="Chatbot con Gemini",
    layout="centered",
)

st.title("Chatbot con Gemini")
st.caption("Aplicación de una sola página conectada a la API de Gemini mediante variables de entorno (`.env`).")

with st.sidebar:
    st.header("⚙️ Parámetros del Modelo")
    st.warning(
        "🚧 **En desarrollo:** Puedes ajustar estos controles, pero todavía no "
        "están conectados a la API de Gemini. El modelo usará su configuración por defecto."
    )

    temperatura = st.slider("Temperatura (creatividad)", 0.0, 2.0, 0.7, 0.1)
    top_p = st.slider("Top-P (Nucleus Sampling)", 0.0, 1.0, 0.95, 0.05)
    max_tokens = st.number_input("Máximo de tokens de salida", 64, 8192, 1024, 64)
    system_instruction = st.text_area(
        "Instrucción del sistema (System Prompt)",
        value="Eres un asistente útil, claro y conciso.",
        height=100,
    )

    st.caption(f"Modelo activo desde `.env`: `{GEMINI_MODEL}`")
    st.caption("Estado de parámetros: **Sin conectar (WIP)**")

    if st.button("🗑️ Limpiar conversación", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pop("gemini_chat", None)
        st.rerun()

if not GEMINI_API_KEY:
    st.error(
        "No se encontró la variable `GEMINI_API_KEY`. Crea un archivo `.env` en "
        "la raíz del proyecto con `GEMINI_API_KEY=tu_clave_aqui` y recarga la aplicación."
    )
    st.stop()


@st.cache_resource
def obtener_cliente_gemini(api_key: str) -> genai.Client:
    return genai.Client(api_key=api_key)


client = obtener_cliente_gemini(GEMINI_API_KEY)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "gemini_chat" not in st.session_state:
    # TODO (En desarrollo): pasar GenerateContentConfig con los parámetros del sidebar
    st.session_state.gemini_chat = client.chats.create(model=GEMINI_MODEL)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Escribe tu mensaje aquí..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            try:
                response = st.session_state.gemini_chat.send_message(prompt)
                reply = response.text or "No se recibió texto en la respuesta."
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception as e:
                st.error(f"Error al consultar la API de Gemini: {e}")
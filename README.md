# Generic Chat Bot

Interactive web application that implements a generic conversational assistant based on language models. This project offers a clean, intuitive, and easy-to-use interface to interact with artificial intelligence in real time, designed to be quickly deployed and serve as a foundation for custom virtual assistants.

**Live application link:** <https://generic-chat-bot.streamlit.app/>

## Technologies Used

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

## Key Features

* **Intuitive Conversational Interface:** User-experience-focused design that enables smooth and clear conversations.

* **Session History:** Maintains the current conversation context throughout the user's session.

* **Real-Time Responses:** Fast query processing powered by Google Gemini with immediate on-screen display.

* **Modular Architecture:** Structured code to facilitate model customization or integration of new features.

* **Cloud Deployment:** Configured and optimized to run directly on Streamlit Community Cloud.

## Product Preview

Below are screenshots of the interface and how the system works:

### Main Interface

![Main Interface](assets/imagen_1.png)

*Description: Overview of the home screen and the message input area.*

## Local Installation and Usage

If you want to run this project in your local environment, follow these steps:

### 1. Clone the repository

```bash
git clone https://github.com/101Delgado/generic-chat-bot.git
cd generic-chat-bot
```

### 2. Create and activate a virtual environment (optional but recommended)

On Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

On macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Configure your Google Gemini API key by creating a `.env` file or adding it to Streamlit secrets in `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your_api_key_here"
```

### 5. Run the application

```bash
streamlit run app.py
```

*(Note: Make sure the main file name matches `app.py` or adjust it accordingly).*

## Project Structure

```text
generic-chat-bot/
├── .streamlit/          # Streamlit configurations and secrets
├── assets/              # Project images and screenshots
├── app.py               # Main application file
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

## Contributions

Contributions are welcome. If you would like to improve this project, please *fork* the repository, create a branch with your changes, and submit a *Pull Request*.

---

# Generic Chat Bot

Aplicación web interactiva que implementa un asistente conversacional genérico basado en modelos de lenguaje. Este proyecto ofrece una interfaz limpia, intuitiva y fácil de usar para interactuar con inteligencia artificial en tiempo real, diseñada para ser desplegada rápidamente y servir como base para asistentes virtuales personalizados.

**Enlace a la aplicación en vivo:** <https://generic-chat-bot.streamlit.app/>

## Tecnologías Utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

## Características Principales

* **Interfaz Conversacional Intuitiva:** Diseño enfocado en la experiencia de usuario que permite mantener conversaciones fluidas y claras.

* **Historial de Sesión:** Mantiene el contexto de la conversación actual durante toda la sesión del usuario.

* **Respuestas en Tiempo Real:** Procesamiento rápido de consultas impulsado por Google Gemini con visualización inmediata en pantalla.

* **Arquitectura Modular:** Código estructurado para facilitar la personalización del modelo o la integración de nuevas funcionalidades.

* **Despliegue en la Nube:** Configurado y optimizado para funcionar directamente en Streamlit Community Cloud.

## Vista Previa del Producto

A continuación se muestran capturas de pantalla de la interfaz y el funcionamiento del sistema:

### Interfaz Principal

![Interfaz Principal](assets/imagen_1.png)

*Descripción: Vista general de la pantalla de inicio y el área de entrada de mensajes.*

## Instalación y Uso Local

Si deseas ejecutar este proyecto en tu entorno local, sigue estos pasos:

### 1. Clonar el repositorio

```bash
git clone https://github.com/101Delgado/generic-chat-bot.git
cd generic-chat-bot
```

### 2. Crear y activar un entorno virtual (opcional pero recomendado)

En Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

En macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Configura tu clave de API de Google Gemini creando un archivo `.env` o añadiéndola a los secretos de Streamlit en `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "tu_clave_de_api_aqui"
```

### 5. Ejecutar la aplicación

```bash
streamlit run app.py
```

*(Nota: Asegúrate de que el nombre del archivo principal coincida con `app.py` o ajústalo según corresponda).*

## Estructura del Proyecto

```text
generic-chat-bot/
├── .streamlit/          # Configuraciones y secretos de Streamlit
├── assets/              # Imágenes y capturas de pantalla del proyecto
├── app.py               # Archivo principal de la aplicación
├── requirements.txt     # Dependencias del proyecto
└── README.md            # Documentación del proyecto
```

## Contribuciones

Las contribuciones son bienvenidas. Si deseas mejorar este proyecto, por favor realiza un *fork* del repositorio, crea una rama con tus cambios y envía un *Pull Request*.

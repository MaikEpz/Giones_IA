import streamlit as st
from app.utils.text_utils import generate_script_gemini

st.title("Creador de Scripts para Videos")

# Sidebar para capturar la Api Key
st.sidebar.header("Configuración de la API")

st.session_state['API_Key'] = st.sidebar.text_input("Cual es tu OpenAI API Key?", type="password")
st.session_state['GOOGLE_API_Key'] = st.sidebar.text_input("Cual es tu Google API Key?", type="password")
st.session_state['GOOGLE_CSE_ID'] = st.sidebar.text_input("Cual es tu Google CSE ID?", type="password")

st.sidebar.image('app/assets/YouTube_logo.png',width=100, use_container_width=False)
st.sidebar.image('app/assets/instagram.png',width=100, use_container_width=False)
st.sidebar.image('app/assets/tiktok.png',width=100, use_container_width=False)

prompt = st.text_input("Escribe el tema del video que quieres crear el script", key="promt")   
st.title("Selecciona la plataforma de Video")

opciones = ["YouTube", "Instagram", "TikTok", "YouTube Shorts"]
plataforma_seleccionada = st.radio("Elige una plataforma:", opciones)
video_length = st.slider("Selecciona la duración del video (en minutos):", key="video_length")
creativity = st.slider("Selecciona el nivel de creatividad:", 0.0, 1.0, 0.8, step=0.1, key="creativity")
submit = st.button("Generar Script")

if submit:
    if not st.session_state['API_Key'] or not st.session_state['GOOGLE_API_Key'] or not st.session_state['GOOGLE_CSE_ID']:
        st.error("Por favor, ingresa todas las claves API en la barra lateral.")
    elif not prompt:
        st.error("Por favor, ingresa un tema para el video.")
    else:
        with st.spinner("Generando script..."):
            search_result, title, script = generate_script_gemini(
                prompt,
                video_length,
                creativity,
                st.session_state['API_Key'],
                st.session_state['GOOGLE_API_Key'],
                st.session_state['GOOGLE_CSE_ID'],
                plataforma_seleccionada
            )
        st.subheader("Título Generado:")
        st.write(title)
        st.subheader("Script Generado:")
        st.write(script)

        st.subheader("Resultados de la Búsqueda en Google Utilizados:")
        with st.expander("Ver Resultados de Búsqueda"):
            st.info(search_result)

        

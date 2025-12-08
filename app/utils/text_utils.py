from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import GoogleSearchAPIWrapper
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage

def generate_script_gemini(
    prompt,
    video_length,
    creativity,
    gemini_api_key, # Cambiado a gemini_api_key
    google_api_key,
    google_cse_id,
    platform
):
    import os

    # Configurar llaves de Google Search
    os.environ["GOOGLE_API_KEY"] = google_api_key
    os.environ["GOOGLE_CSE_ID"] = google_cse_id
    
    # ⚠️ Configurar la clave de Gemini
    # Para usar ChatGoogleGenerativeAI, la clave puede estar en el entorno
    # o pasarse directamente al constructor. La pasaremos directamente aquí.

    # ♊ Modelo Gemini (¡Gratuito dentro del Free Tier!)
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", # Modelo potente y eficiente (ideal para el nivel gratuito)
        temperature=creativity,
        api_key=gemini_api_key # Usar la clave de Gemini
    )

    # --- TEMPLATE PARA GENERAR TÍTULO ---
    title_template = ChatPromptTemplate.from_messages([
        ("system", "Eres un generador de títulos altamente atractivos."),
        ("human", "Dame un título atractivo para un video de {platform} sobre: {subject}")
    ])

    # --- TEMPLATE PARA GENERAR GUION ---
    script_template = ChatPromptTemplate.from_messages([
        ("system", "Eres un creador de guiones profesionales."),
        ("human",
         "Genera un guion detallado para un video de {platform} titulado '{title}' "
         "con una duración de {duration} minutos. Utiliza esta información de Google: {google_info}. "
         "Hazlo atractivo, claro y adaptado a la plataforma.")
    ])

    # Crear pipeline (sustituto moderno de LLMChain)
    title_chain = title_template | llm
    script_chain = script_template | llm

    # --- GOOGLE SEARCH ---
    google_search = GoogleSearchAPIWrapper(k=5)
    google_info = google_search.run(prompt)

    # Generar título
    title_response = title_chain.invoke({
        "platform": platform,
        "subject": prompt
    })
    title = title_response.content

    # Generar guion final
    script_response = script_chain.invoke({
        "title": title,
        "google_info": google_info,
        "duration": video_length,
        "platform": platform
    })
    script = script_response.content

    return google_info, title, script
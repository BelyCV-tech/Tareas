import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

try:
    # Asegúrate de haber configurado esta variable de entorno
    genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
except KeyError:
    print("Error: La variable de entorno GOOGLE_API_KEY no está configurada.")
    print("Por favor, configúrala antes de ejecutar el script.")
    sys.exit(1)

def intelligent_debugger(code: str):
    """
    Analiza código usando la API de Gemini para detectar bugs, proponer soluciones y
    ofrecer métricas de calidad.
    """
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = f"""
    Eres un depurador de código inteligente. Analiza el siguiente fragmento de código de Python para encontrar bugs, errores comunes, y posibles mejoras. Tu respuesta debe ser clara, concisa y seguir esta estructura:

    1. **Análisis de Errores**: Identifica si hay errores de sintaxis, lógicos, de tipo o cualquier otro bug. Explica por qué ocurren. Si no hay errores, indica que el código es funcional.
    2. **Solución Propuesta**: Proporciona el fragmento de código corregido y explica cómo la solución arregla el problema. Si el código no tiene errores, indica que está listo para producción.
    3. **Métricas y Calidad**: Proporciona una evaluación de la calidad del código, sugiriendo mejoras en legibilidad, eficiencia o mejores prácticas.

    Código a analizar:
    ```
    {code}
    ```
    """
    
    print("🚀 Analizando código con la API de Gemini...\n")
    
    try:
        response = model.generate_content(prompt)
        print("--- Resultados del Análisis ---")
        print(response.text)
    except Exception as e:
        print("❌ ¡Error al contactar a la IA!")
        print(f"Mensaje del error: {e}")
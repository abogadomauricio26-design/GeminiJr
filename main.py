# main.py
import os
from google import genai
from google.genai import types

# --- CONFIGURACIÓN DE SEGURIDAD (La Unidad de Acto) ---
# Se asume que has configurado la autenticación de gcloud.
# Si el código se ejecuta en tu Mac, usará las credenciales de gcloud auth login.
# Si se ejecuta en Cloud, usará las credenciales de servicio.

def analizar_documento_juridico(texto_legal: str):
    """
    Función base de GeminiJr para analizar y clasificar texto jurídico.
    """
    try:
        cliente = genai.Client()
        system_instruction = (
            "Eres el asistente legal experto de 'La Unidad de Acto'. Tu función es "
            "analizar el texto legal proporcionado con base en la jurisprudencia "
            "y las normas de Ecuador. Debes responder con concisión y precisión jurídica."
        )

        prompt = f"Analiza el siguiente texto legal y extrae los puntos de riesgo o incumplimiento en la ley ecuatoriana: \n\n{texto_legal}"

        response = cliente.models.generate_content(
            model='gemini-2.5-pro',
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction
            )
        )
        return response.text
        
    except Exception as e:
        return f"Error en la ejecución del modelo: {e}"

if __name__ == "__main__":
    
    texto_prueba = (
        "En virtud del Art. 24 de la Ley Orgánica de Garantías Jurisdiccionales, "
        "se establece que toda persona tendrá derecho a la inviolabilidad de su domicilio, "
        "sin que pueda ser allanado sin previa orden judicial, salvo en caso de delito flagrante."
    )
    
    print("--- INICIANDO ANÁLISIS JURÍDICO ---")
    resultado = analizar_documento_juridico(texto_prueba)
    print("\n[Resultado del Análisis de GeminiJr]:")
    print(resultado)

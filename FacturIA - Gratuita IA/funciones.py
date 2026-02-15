import openai
import pymupdf as fitz
from dotenv import load_dotenv
import os
import pandas as pd
from io import StringIO
from prompt import prompt

# Cargar variables de entorno desde el archivo .env
load_dotenv(".env")


# Obtener la clave de API de OpenAI o la IA que vayas a usar desde las variables de entorno
OPENROUTER_API_KEY   = os.getenv("OPENROUTER_API_KEY")


def extraer_texto_pdf(ruta_pdf):

    doc = fitz.open(ruta_pdf)  # Abrir PDF
    text = "\n".join([page.get_text("text") for page in doc])  # Extraer texto
    return text


def estructurar_texto(texto):
    """Envía el texto a OpenAI y obtiene la respuesta estructurada en CSV,
    asegurando que solo devuelva datos válidos o 'error' en caso de problema."""
    #el Cliente
    cliente = openai.OpenAI(api_key=OPENROUTER_API_KEY ,base_url="https://openrouter.ai/api/v1") #debes poner la url de tu modelo a no ser que tengas la de ChatGPT, en ese caso no es necesario el base_url

    respuesta = cliente.chat.completions.create(
        model="mistralai/mistral-7b-instruct",
        messages=[
            {
                "role": "system",
                "content": "Eres un experto en extracción de datos de facturas. Devuelve solo el CSV sin explicaciones ni mensajes adicionales. Si no puedes extraer datos, devuelve exactamente la palabra 'error' sin comillas.Deve ser un solo CSV no varios.",
            },
            {
                "role": "user",
                "content": prompt + "\n Este es el texto a parsear:\n" + texto,
            },  
        ],
    )
    # Obtener el contenido de la respuesta
    csv_respuesta = respuesta.choices[0].message.content.strip()
    #depuracion
    print(f"📝 Respuesta de la IA:\n{csv_respuesta}\n{'='*50}")
    return csv_respuesta
   


def csv_a_dataframe(csv):
    """Convierte el texto CSV en un DataFrame de pandas, asegurando que 'importe' sea numérico."""

    #simple depuracion
    print(f"📄 CSV recibido:\n{csv}\n{'='*30}")
    # Definir los tipos de datos para cada columna
    dtype_cols = {
        "fecha_factura": str,
        "proveedor": str,
        "concepto": str,
        "categoria":str,
        "importe": str,  
        "iva": str,
        "moneda": str,
    }

    # Leer el CSV en un DataFrame con los tipos especificados
    df_temp = pd.read_csv(StringIO(csv), delimiter=";", dtype=dtype_cols)

    # Convertir 'importe' a float, asegurando que los valores con coma se conviertan correctamente
    df_temp["importe"] = pd.to_numeric(
        df_temp["importe"].str.replace(",", "."), errors="coerce"
    )
    #Lo mismo pero para el iva
    df_temp["iva"] = pd.to_numeric(
        df_temp["iva"].str.replace(",", "."), errors="coerce"
    )

    return df_temp

#Este codigo lo construi en base a un video en YOUTUBE el Cual es de un analista de datos real que ocupaba ver y analizar gastos de su empresa
#En el video se muestra la necesidad de automatizar la lectura de facturas en PDF y extraer datos clave para su análisis financiero.
#Yo lo Modifique para que funcionara con la moneda de Costa Rica y ademas agregue la funcionalidad de guardar los datos en una base de datos SQLite para facilitar su gestión y consulta posterior.
#Tambien le anadi manejo de errores para asegurar que el proceso sea robusto y pueda manejar archivos problematicos sin interrumpir la ejecución completa. Aprovechando mis buenas bases en programacion y analisis de datos de la Universidad.


import traceback
import funciones
import pandas as pd
import os
from sqlalchemy import create_engine
import glob

# Crear un DataFrame vacio para almacenar todas las facturas
df = pd.DataFrame()

#Buscar solo PDFs
pdf_files = glob.glob("./facturas/**/*.pdf", recursive=True)

print(f"🔍 Encontrados {len(pdf_files)} archivos PDF para procesar")

# Recorrer todos los archivos PDF encontrados
for ruta_pdf in pdf_files:
    print(f"\n{'='*60}")
    print(f"📄 Procesando factura: {ruta_pdf}")
    
    try:
        
            
        # Extraer texto de la factura
        texto_no_estructurado = funciones.extraer_texto_pdf(ruta_pdf)
        
        # Mostrar preview del texto 
        if texto_no_estructurado:
            # Mostrar solo los primeros 300 caracteres
            preview = texto_no_estructurado[:300]
            print(f"Preview: {preview}...")
        else:
            print("No se pudo extraer el PDF")
            continue
        
        # Estructurar el texto de la factura
        texto_estructurado = funciones.estructurar_texto(texto_no_estructurado)
        
        # Procesamos si el texto estructurado no es 'error'
        if texto_estructurado and texto_estructurado.lower() != 'error':
            # Convertir texto estructurado en dataframe
            df_factura = funciones.csv_a_dataframe(texto_estructurado)
            
           
            # Anexar el dataframe de la factura al dataframe general
            df = pd.concat([df, df_factura], ignore_index=True)
            print(f"Factura procesada exitosamente")
            
        else:
            print(f"No se pudo estructurar la factura")
            
    except Exception as e:
        print(f" Error procesando {os.path.basename(ruta_pdf)}: {e}")
        traceback.print_exc()
        continue

    

    # Eliminar las columnas no esenciales
    ## en caso hipotetico aqui no eliminamos las columnas(solo descomentar la siguiente linea para quitar la moneda) o limitar las columnas:   
    # df = df.iloc[:, 0:5]
    

if not df.empty:
    #Depuracion de respuesta
    print(f"\n📊 DataFrame antes de transformaciones:")
    print(f"Columnas: {list(df.columns)}")
    print(f"Filas: {len(df)}")


    ## Conversión de moneda si es necesario
    if 'moneda' in df.columns:
        # Convertir dólares a colones
        # Si la moneda es "dolares" convertir a Colones(Costa Rica) multiplicando por 503,55 al tipo cambio hoy (14 de ocutubre 2025)
    
        if 'dolares' in df['moneda'].values:
            print("\nConvirtiendo dólares a colones...")
            df.loc[df["moneda"] == "dolares", "importe"] *= 498.31
            
            # También convertir el IVA si existe
        if 'iva' in df.columns:
            df.loc[df["moneda"] == "dolares", "iva"] *= 498.31
    else:
        print("-- Advertencia --: No se encontró columna 'moneda'")
        print(f"Columnas disponibles: {list(df.columns)}")

    #mini review para el control
    print(f"\n💵 RESUMEN FINANCIERO COLONES:")
    print(f"   Total de importes: {df['importe'].sum():,.2f}")
    print(f"   Total de IVA: {df['iva'].sum():,.2f}")
    print(f"   Total general: {(df['importe'].sum() + df['iva'].sum()):,.2f}")


    # Guardar el DataFrame final en una bbdd sqlite
    # Crear una conexión a la base de datos SQLite
    engine = create_engine("sqlite:///facturas.db")

    # Guardar el DataFrame final en una bbdd sqlite, añadiendo los datos en lugar de reemplazarlos
    df.to_sql("facturas", engine, if_exists="append", index=False)

    # Cerrar la conexión a la base de datos
    engine.dispose()

    print("Proceso de extracción y estructuración de facturas completado exitosamente.")
    print("Datos guardados en la base de datos 'facturas.db'.")
    print(f"Se procesaron {len(df)} facturas en total.")

#Else por si las facturas fallan
else:
    print("⚠️ No se procesó ninguna factura. Verifica:")
    print("  1. Que haya archivos PDF en las carpetas")
    print("  2. Que la API key este configurada")
    print("  3. Que la librerías esten instaladas correctamente")

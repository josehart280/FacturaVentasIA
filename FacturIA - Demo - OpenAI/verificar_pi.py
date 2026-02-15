import fitz

print(f" fitz importado correctamente")
print(f"Versión: {fitz.__doc__.split('Version')[1].split()[0] if 'Version' in fitz.__doc__ else 'Desconocida'}")
print(f"Atributos disponibles: {[attr for attr in dir(fitz) if not attr.startswith('_')]}")

# crear un documento
print("\n✅ Probando fitz.open()...")
try:
    #instalado
    doc = fitz.open
    print("fitz.open está disponible")
except AttributeError:
    print("fitz.open NO está disponible")
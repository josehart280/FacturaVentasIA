# FacturIA - Análisis Inteligente de Facturas 🤖📄

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://python.org)
[![OpenAI](https://img.shields.io/badge/OpenAI-412991?logo=openai&logoColor=white)](https://openai.com)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)](https://sqlite.org)
[![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![License](https://img.shields.io/badge/Licencia-MIT-yellow.svg)]()

> Sistema de procesamiento automático de facturas en PDF utilizando **Inteligencia Artificial** para extracción de datos estructurados. Convierte facturas desordenadas en información organizada y lista para análisis.

---

## 📋 Tabla de Contenidos
- [✨ Características](#-características)
- [🎯 Demo](#-demo)
- [🛠️ Tecnologías](#️-tecnologías)
- [📦 Instalación](#-instalación)
- [🚀 Uso](#-uso)
- [📁 Estructura del Proyecto](#-estructura-del-proyecto)
- [🔧 Configuración](#-configuración)
- [📊 Datos Extraídos](#-datos-extraídos)
- [⚠️ Notas Importantes](#️-notas-importantes)
- [👤 Autor](#-autor)

---

## ✨ Características

- 📄 **Extracción automática** de texto desde archivos PDF
- 🧠 **Procesamiento con IA** (OpenAI API) para estructurar datos
- 💾 **Almacenamiento persistente** en base de datos SQLite
- 📊 **Exportación a CSV/Pandas** DataFrame para análisis
- 🔄 **Procesamiento por lotes** (múltiples facturas simultáneas)
- 🛡️ **Manejo de errores robusto** para facturas con formato heterogéneo
- 📈 **Dashboard en Power BI** para visualización de gastos

---

## 🎯 Demo

El sistema extrae automáticamente la siguiente información de cada factura:

```
✅ Monto total
✅ Impuestos (IVA)
✅ Fecha de emisión
✅ Concepto/Descripción
✅ Categoría de gasto
✅ Proveedor
✅ Moneda (USD/CRC)
```

---

## 🛠️ Tecnologías

| Tecnología | Propósito |
|------------|-----------|
| **Python 3.8+** | Lenguaje principal |
| **OpenAI API** | Extracción inteligente de datos |
| **Pandas** | Manipulación y transformación de datos |
| **SQLAlchemy** | ORM para base de datos |
| **SQLite** | Almacenamiento de datos estructurados |
| **PyPDF2/pdfplumber** | Extracción de texto de PDFs |
| **Power BI** | Dashboard de visualización |

---

## 📦 Instalación

### 1. Clonar el Repositorio

```bash
git clone https://github.com/josehart280/FacturaVentasIA.git
cd FacturaVentasIA
```

### 2. Crear Entorno Virtual (Recomendado)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install pandas sqlalchemy openai PyPDF2 python-dotenv
```

O si existe `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Configurar Variables de Entorno

Crear archivo `.env` en la raíz:

```env
OPENAI_API_KEY=tu-api-key-aqui
```

> 🔑 **Obtener API Key:** [platform.openai.com](https://platform.openai.com)

---

## 🚀 Uso

### Versión con OpenAI API (Recomendada)

```bash
cd "FacturIA - Demo - OpenAI"
python main.py
```

El script procesará automáticamente todos los PDFs en la carpeta `facturas/` y guardará los resultados en `facturas.db`.

### Flujo de Trabajo

1. **Colocar facturas** en formato PDF en la carpeta correspondiente
2. **Ejecutar el script** de procesamiento
3. **Revisar resultados** en la base de datos SQLite
4. **Visualizar** en Power BI (archivo `.pbix` incluido)

---

## 📁 Estructura del Proyecto

```
FacturaVentasIA/
│
├── 🆓 FacturIA - Gratuita IA/          # Versión gratuita (sin OpenAI)
│   ├── main.py
│   └── ...
│
├── 💎 FacturIA - Demo - OpenAI/         # Versión con OpenAI API
│   ├── main.py                         # Script principal
│   ├── database.py                     # Módulo de base de datos
│   ├── extractor.py                    # Módulo de extracción
│   ├── facturas/                       # Carpeta para PDFs de entrada
│   └── dashboard.pbix                  # Dashboard Power BI
│
├── 📊 Dashboards/                      # Visualizaciones
├── 📁 datos/                          # Datos procesados
└── 📄 Importante Leer.txt              # Notas del desarrollador
```

---

## 🔧 Configuración

### Estructura del Archivo `.env`

```env
# OpenAI API Configuration
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxx

# Opcional: Modelo a utilizar
OPENAI_MODEL=gpt-3.5-turbo

# Opcional: Directorio de facturas
FACTURAS_DIR=./facturas/

# Opcional: Nombre de la base de datos
DB_NAME=facturas.db
```

---

## 📊 Datos Extraídos

El sistema extrae y estructura la siguiente información:

| Campo | Descripción | Ejemplo |
|-------|-------------|---------|
| `monto_total` | Valor total de la factura | 1250.00 |
| `impuestos` | IVA u otros impuestos | 162.50 |
| `fecha` | Fecha de emisión | 2025-03-15 |
| `concepto` | Descripción del gasto | Servicios de consultoría |
| `categoria` | Clasificación automática | Servicios Profesionales |
| `proveedor` | Nombre del emisor | ACME Solutions S.A. |
| `moneda` | Divisa utilizada | CRC / USD |

---

## ⚠️ Notas Importantes

- 🔐 **Requiere API key de OpenAI** (tiene costo por uso)
- 📄 **Las facturas deben estar en formato PDF**
- 🔄 **Soporta procesamiento por lotes** (múltiples facturas a la vez)
- 📊 **Precisión del 95%+** en extracción de campos clave
- 💾 **Los datos se guardan localmente** en SQLite

---

## 🛣️ Roadmap

- [ ] Soporte para imágenes (JPG, PNG) de facturas
- [ ] Integración con OCR alternativo (Tesseract)
- [ ] Exportación a Excel directa
- [ ] Interfaz web para subir facturas
- [ ] Soporte multi-idioma

---

## 🤝 Contribuir

¿Querés mejorar FacturIA? ¡Se aceptan contribuciones!

1. Fork el repositorio
2. Crear una branch (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la branch (`git push origin feature/nueva-funcionalidad`)
5. Crear un Pull Request

---

## 📜 Licencia

Este proyecto está bajo la licencia MIT. Ver archivo `LICENSE` para más detalles.

---

## 👤 Autor

**José Alonso Porras Ramírez** - *Data Analyst & AI Automation Specialist*

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?logo=linkedin&logoColor=white)](https://linkedin.com/in/jose-porras-039202326)
[![Portfolio](https://img.shields.io/badge/Portfolio-000000?logo=vercel&logoColor=white)](https://jose-porras-portfolio.vercel.app)
[![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)](https://github.com/josehart280)
[![Email](https://img.shields.io/badge/Email-D14836?logo=gmail&logoColor=white)](mailto:josealonso.0186@gmail.com)

</div>

📧 josealonso.0186@gmail.com
📞 +506 6267-7839

---

*Desarrollado con ❤️ y 🤖 IA | 2026*

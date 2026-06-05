# 📄 Lector de CFDI - SAT México

![Versión](https://img.shields.io/badge/versión-1.0-blue)
![Python](https://img.shields.io/badge/python-3.12-green)
![Licencia](https://img.shields.io/badge/licencia-MIT-yellow)

## 🎯 ¿Qué hace este programa?

Aplicación con interfaz gráfica que **lee archivos PDF de consulta de CFDI** del SAT, **extrae los totales** de cada comprobante fiscal y **suma solo aquellos que están VIGENTES**.

### Características principales:
- ✅ **Arrastrar y soltar** archivos PDF
- ✅ **Procesamiento múltiple** (varios PDFs a la vez)
- ✅ **Extracción automática** de datos CFDI
- ✅ **Suma exclusiva** de comprobantes vigentes
- ✅ **Reporte detallado** en colores
- ✅ **Exportable** (puedes copiar los resultados)

## 📋 ¿Qué información extrae?

| Campo | Descripción |
|-------|-------------|
| **Folio Fiscal** | Identificador único del CFDI |
| **RFC Emisor** | RFC de quien emite la factura |
| **Nombre Emisor** | Razón social del emisor |
| **Total** | Monto del comprobante |
| **Estado** | Vigente / Cancelado |
| **Efecto** | Ingreso / Egreso / Traslado |
| **Fecha Emisión** | Fecha del comprobante |

## 🚀 Cómo usar el programa (usuario final)

### Opción A: Usar el ejecutable (.exe) - Windows

1. **Descarga** `LectorCFDI.exe` desde la sección "Actions" o "Releases"
2. **Haz doble clic** para ejecutarlo (no necesita instalar Python)
3. **Arrastra tus PDFs** a la ventana o usa los botones
4. **Haz clic en "Procesar"**
5. **Revisa el resultado** y la suma total

### Opción B: Ejecutar desde código fuente (Linux/Mac/Windows con Python)

```bash
# Clonar el repositorio
git clone https://github.com/Touh24/lector-cfdi-exe.git
cd lector-cfdi-exe

# Crear entorno virtual
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Instalar dependencias
pip install pdfplumber pillow

# Ejecutar
python src/lector_cfdi_gui.py
📦 Requisitos del sistema
Sistema	Requisito
Windows	Windows 7, 8, 10, 11 (ejecutable .exe)
Linux	Python 3.10+ (código fuente)
macOS	Python 3.10+ (código fuente)
🔧 Tecnologías utilizadas
Python 3.12 - Lenguaje de programación

Tkinter - Interfaz gráfica

pdfplumber - Extracción de texto de PDFs

PyInstaller - Empaquetado para Windows (.exe)

GitHub Actions - CI/CD para compilación automática

📂 Estructura del proyecto
text
lector-cfdi-exe/
├── src/
│   └── lector_cfdi_gui.py   # Código principal
├── .github/
│   └── workflows/
│       └── build.yml         # Compilación automática
├── README.md                  # Este archivo
└── .gitignore                # Archivos ignorados
⚠️ Notas importantes
El programa solo funciona con PDFs de consulta del SAT (formato estándar)

No procesa facturas escaneadas (solo texto digital)

El antivirus puede alertar sobre el .exe (es falso positivo por PyInstaller)

Los cancelados NO se suman (solo comprobantes VIGENTES)

🐛 Reportar problemas
Si encuentras algún error o tienes sugerencias:

Abre un "Issue" en GitHub

Adjunta el PDF que causó el problema (si es posible)

Describe qué esperabas que pasara

📄 Licencia
Este proyecto es de código abierto. Puedes usarlo, modificarlo y compartirlo libremente.

👨‍💻 Autor
Touh24 - GitHub

⭐ ¿Te fue útil?
Si este proyecto te ayudó, dale una estrella ⭐ en GitHub. ¡Me motiva a seguir mejorándolo!

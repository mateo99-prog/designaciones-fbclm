# 🏀 Designaciones FBCLM — Gestor Automático para Árbitros

Aplicación creada por **Mateo Hidalgo (@mateo99-prog)**  
Diseñada para árbitros de la **Federación de Baloncesto de Castilla-La Mancha (FBCLM)**.

## 📌 ¿Qué hace esta aplicación?

- Lee automáticamente tus **designaciones arbitrales** desde archivos PDF.  
- Extrae información clave: partidos, horarios, categorías, pabellones, árbitros, mesa…  
- Genera un **resumen del fin de semana**.  
- Calcula tus **ingresos por partidos, dietas y kilometraje**.  
- Crea un **PDF mensual automático** con tus ganancias.  
- Guarda todo en carpetas organizadas.  
- Funciona con **Tkinter**, sin instalación complicada.

## 📂 Estructura del proyecto

PROGRAMA/
│
├── app.py
├── logic.py
├── config.json
├── ingresos.json
├── estado.json
│
├── PDF/          # Aquí pones tus designaciones
└── RESUMENES/    # Aquí se generan los PDFs mensuales


## 🚀 Cómo ejecutar la aplicación

1. Instala Python 3.10 o superior.  
2. Instala las dependencias: pip install PyPDF2,  reportlab   
3. Ejecuta la aplicación: python app.py

   
## 🛠 Tecnologías usadas

- Python  
- Tkinter  
- PyPDF2  
- ReportLab  
- Git + GitHub  

## 📄 Licencia

Este proyecto está bajo licencia **MIT**.  
Puedes usarlo, modificarlo y compartirlo libremente.

---

# ⭐ 2) `.gitignore` (cópialo en `.gitignore`)

```gitignore
# Python
__pycache__/
*.pyc

# PDFs generados
PDF/
RESUMENES/

# Archivos temporales
*.log
*.tmp

# Configuración local
config.json
estado.json
ingresos.json

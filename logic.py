import os
import json
import datetime
import subprocess
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from PyPDF2 import PdfReader
import re

# ============================================================
#   RUTAS RELATIVAS (todo basado en la carpeta PROGRAMA)
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_DIR = os.path.join(BASE_DIR, "PDF")
RESUMENES_DIR = os.path.join(BASE_DIR, "RESUMENES")
INGRESOS_FILE = os.path.join(BASE_DIR, "ingresos.json")
ESTADO_FILE = os.path.join(BASE_DIR, "estado.json")
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")

# ============================================================
#   CREACIÓN AUTOMÁTICA DE CARPETAS Y ARCHIVOS
# ============================================================

def inicializar_entorno():
    os.makedirs(PDF_DIR, exist_ok=True)
    os.makedirs(RESUMENES_DIR, exist_ok=True)

    if not os.path.exists(INGRESOS_FILE):
        with open(INGRESOS_FILE, "w", encoding="utf-8") as f:
            json.dump({}, f, indent=4)

    if not os.path.exists(ESTADO_FILE):
        with open(ESTADO_FILE, "w", encoding="utf-8") as f:
            json.dump({"pendiente_mostrar": ""}, f, indent=4)

    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump({
                "direccion_origen": "",
                "openrouteservice_api_key": ""
            }, f, indent=4)

# ============================================================
#   LECTURA DE CONFIG
# ============================================================

def cargar_config():
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# ============================================================
#   LECTURA DE PDF DE DESIGNACIÓN
# ============================================================

def leer_pdf(ruta_pdf):
    reader = PdfReader(ruta_pdf)
    texto = ""
    for page in reader.pages:
        texto += page.extract_text() + "\n"
    return texto

# ============================================================
#   EXTRACCIÓN DE DATOS DE LA DESIGNACIÓN
# ============================================================

def extraer_datos_designacion(texto):
    fecha = re.search(r"(\d{2}/\d{2}/\d{4})", texto)
    partidos = re.findall(r"Partido", texto)

    return {
        "fecha": fecha.group(1) if fecha else "00/00/0000",
        "partidos": len(partidos)
    }

# ============================================================
#   REGISTRO DE INGRESOS MENSUALES
# ============================================================

def registrar_ingresos(datos):
    with open(INGRESOS_FILE, "r", encoding="utf-8") as f:
        ingresos = json.load(f)

    fecha = datetime.datetime.strptime(datos["fecha"], "%d/%m/%Y")
    clave_mes = fecha.strftime("%Y-%m")

    if clave_mes not in ingresos:
        ingresos[clave_mes] = []

    ingresos[clave_mes].append(datos)

    with open(INGRESOS_FILE, "w", encoding="utf-8") as f:
        json.dump(ingresos, f, indent=4)

# ============================================================
#   GENERACIÓN DE PDF MENSUAL
# ============================================================

def generar_pdf_mensual():
    hoy = datetime.date.today()
    clave_mes = hoy.strftime("%Y-%m")
    nombre_pdf = f"Mateo-Hidalgo-Resumen-{clave_mes}.pdf"
    ruta_pdf = os.path.join(RESUMENES_DIR, nombre_pdf)

    if os.path.exists(ruta_pdf):
        return ruta_pdf

    with open(INGRESOS_FILE, "r", encoding="utf-8") as f:
        ingresos = json.load(f)

    if clave_mes not in ingresos:
        return None

    c = canvas.Canvas(ruta_pdf, pagesize=A4)
    c.setFont("Helvetica", 14)
    c.drawString(50, 800, f"Resumen mensual — {clave_mes}")

    y = 760
    total_mes = 0

    for item in ingresos[clave_mes]:
        linea = f"{item['fecha']} — {item['partidos']} partidos — Total: {item['total']} €"
        c.drawString(50, y, linea)
        y -= 20
        total_mes += item["total"]

    c.drawString(50, y - 20, f"TOTAL MES: {total_mes} €")
    c.save()

    with open(ESTADO_FILE, "w", encoding="utf-8") as f:
        json.dump({"pendiente_mostrar": ruta_pdf}, f, indent=4)

    return ruta_pdf

# ============================================================
#   ABRIR PDF MENSUAL AL INICIAR
# ============================================================

def abrir_pdf_pendiente():
    with open(ESTADO_FILE, "r", encoding="utf-8") as f:
        estado = json.load(f)

    ruta = estado.get("pendiente_mostrar", "")

    if ruta and os.path.exists(ruta):
        subprocess.Popen([ruta], shell=True)
        estado["pendiente_mostrar"] = ""
        with open(ESTADO_FILE, "w", encoding="utf-8") as f:
            json.dump(estado, f, indent=4)

# ============================================================
#   HORARIO DEL FINDE
# ============================================================

def generar_horario(partidos):
    bloques = {
        "sabado_mañana": [],
        "sabado_tarde": [],
        "domingo_mañana": []
    }

    for p in partidos:
        fecha = datetime.datetime.strptime(p["fecha"], "%d/%m/%Y")
        hora = datetime.datetime.strptime(p["hora"], "%H:%M").time()

        if fecha.weekday() == 5:  # sábado
            if hora < datetime.time(14, 0):
                bloques["sabado_mañana"].append(p)
            else:
                bloques["sabado_tarde"].append(p)

        elif fecha.weekday() == 6:  # domingo
            bloques["domingo_mañana"].append(p)

    def formatear(nombre, lista):
        if not lista:
            return f"{nombre.upper()}\n— No hay partidos —\n\n"

        texto = f"{nombre.upper()}\n"
        for p in lista:
            texto += f"{p['hora']} — {p['categoria']} — {p['local']} vs {p['visitante']}\n"
        texto += "\n"
        return texto

    return (
        formatear("Sábado — Mañana", bloques["sabado_mañana"]) +
        formatear("Sábado — Tarde", bloques["sabado_tarde"]) +
        formatear("Domingo — Mañana", bloques["domingo_mañana"])
    )

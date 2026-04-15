import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from logic import (
    inicializar_entorno,
    leer_pdf,
    extraer_datos_designacion,
    registrar_ingresos,
    generar_pdf_mensual,
    abrir_pdf_pendiente,
    generar_horario,
)

# ============================================================
#   INICIALIZAR ENTORNO Y ABRIR PDF MENSUAL PENDIENTE
# ============================================================

inicializar_entorno()
abrir_pdf_pendiente()

# ============================================================
#   INTERFAZ TKINTER
# ============================================================

root = tk.Tk()
root.title("Gestor de Designaciones — Mateo Hidalgo")
root.geometry("800x600")

# Caja de texto para mostrar resultados
texto_salida = scrolledtext.ScrolledText(root, width=90, height=25)
texto_salida.pack(pady=10)

ruta_pdf_seleccionado = None

# ============================================================
#   FUNCIONES DE BOTONES
# ============================================================

def seleccionar_pdf():
    global ruta_pdf_seleccionado
    ruta_pdf_seleccionado = filedialog.askopenfilename(
        title="Seleccionar PDF de designación",
        filetypes=[("PDF files", "*.pdf")]
    )
    if ruta_pdf_seleccionado:
        texto_salida.insert(tk.END, f"PDF seleccionado:\n{ruta_pdf_seleccionado}\n\n")

def leer_designacion():
    if not ruta_pdf_seleccionado:
        messagebox.showerror("Error", "Primero selecciona un PDF.")
        return

    try:
        texto = leer_pdf(ruta_pdf_seleccionado)
        datos = extraer_datos_designacion(texto)

        texto_salida.insert(tk.END, "=== DATOS EXTRAÍDOS ===\n")
        texto_salida.insert(tk.END, f"Fecha: {datos['fecha']}\n")
        texto_salida.insert(tk.END, f"Partidos: {datos['partidos']}\n\n")

        # Registrar ingresos (ejemplo simple)
        datos_ingreso = {
            "fecha": datos["fecha"],
            "partidos": datos["partidos"],
            "importe_partidos": datos["partidos"] * 14,
            "importe_km": 0,
            "dieta": 0,
            "total": datos["partidos"] * 14
        }

        registrar_ingresos(datos_ingreso)
        texto_salida.insert(tk.END, "Ingresos registrados correctamente.\n\n")

    except Exception as e:
        messagebox.showerror("Error", f"No se pudo leer el PDF:\n{e}")

def generar_pdf_mensual_btn():
    ruta = generar_pdf_mensual()
    if ruta:
        texto_salida.insert(tk.END, f"PDF mensual generado:\n{ruta}\n\n")
        os.startfile(ruta)
    else:
        texto_salida.insert(tk.END, "No hay datos para generar el resumen mensual.\n\n")

def generar_horario_btn():
    # EJEMPLO: lista de partidos (en tu versión real vendrá del PDF)
    partidos = [
        {"fecha": "18/04/2026", "hora": "10:30", "categoria": "Cadete", "local": "Equipo A", "visitante": "Equipo B"},
        {"fecha": "18/04/2026", "hora": "12:30", "categoria": "Infantil", "local": "Equipo C", "visitante": "Equipo D"},
        {"fecha": "19/04/2026", "hora": "10:00", "categoria": "Junior", "local": "Equipo E", "visitante": "Equipo F"},
    ]

    horario = generar_horario(partidos)
    texto_salida.insert(tk.END, "=== HORARIO DEL FINDE ===\n")
    texto_salida.insert(tk.END, horario + "\n")

# ============================================================
#   BOTONES
# ============================================================

frame_botones = tk.Frame(root)
frame_botones.pack(pady=10)

btn_sel = tk.Button(frame_botones, text="Seleccionar PDF", width=20, command=seleccionar_pdf)
btn_sel.grid(row=0, column=0, padx=5)

btn_leer = tk.Button(frame_botones, text="Leer designación", width=20, command=leer_designacion)
btn_leer.grid(row=0, column=1, padx=5)

btn_resumen = tk.Button(frame_botones, text="Generar PDF mensual", width=20, command=generar_pdf_mensual_btn)
btn_resumen.grid(row=0, column=2, padx=5)

btn_horario = tk.Button(frame_botones, text="Horario del finde", width=20, command=generar_horario_btn)
btn_horario.grid(row=0, column=3, padx=5)

# ============================================================
#   EJECUTAR APP
# ============================================================

root.mainloop()

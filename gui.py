import customtkinter as ctk
import tkinter.ttk as ttk
import subprocess
import os
import sys

# para encontrar los .exe cuando se empaqueta con pyinstaller
if getattr(sys, 'frozen', False):
    BASE = sys._MEIPASS
else:
    BASE = os.path.dirname(os.path.abspath(__file__))

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Analizador Léxico y Sintáctico - MiniLang")
app.geometry("900x600")

# colores por tipo de resultado
COLORES = {
    "RESERVADA": "#4FC3F7", "TIPO": "#81C784",
    "IDENTIFICADOR": "#FFFFFF", "NUM_ENTERO": "#FFB74D",
    "NUM_DECIMAL": "#FFB74D", "CADENA": "#F48FB1",
    "OPERADOR": "#CE93D8", "SIMBOLO": "#B0BEC5",
    "ERROR": "#EF5350", "OK": "#66BB6A",
}

def guardar_codigo():
    os.makedirs("output", exist_ok=True)
    with open("output/codigo.txt", "w") as f:
        f.write(entrada.get("1.0", "end"))

def mostrar_resultados(archivo, titulo):
    tabla.delete(*tabla.get_children())
    titulo_resultado.configure(text=titulo)
    if not os.path.exists(archivo):
        return
    with open(archivo, "r") as f:
        for i, linea in enumerate(f.readlines()):
            linea = linea.strip()
            if "," not in linea:
                continue
            tipo, valor = linea.split(",", 1)
            tabla.insert("", "end", values=(i+1, tipo, valor), tags=(tipo,))
            tabla.tag_configure(tipo, foreground=COLORES.get(tipo, "#FFF"))

def analizar_lexico():
    guardar_codigo()
    subprocess.run([os.path.join(BASE, "analizador.exe"), "output/codigo.txt", "output/tokens.txt"],
                   capture_output=True)
    mostrar_resultados("output/tokens.txt", "Tokens detectados")

def analizar_sintaxis():
    guardar_codigo()
    subprocess.run([os.path.join(BASE, "analizador_sint.exe"), "output/codigo.txt", "output/sintaxis.txt"],
                   capture_output=True)
    mostrar_resultados("output/sintaxis.txt", "Análisis sintáctico")

# entrada del codigo
frame_izq = ctk.CTkFrame(app)
frame_izq.pack(side="left", fill="both", expand=True, padx=10, pady=10)

ctk.CTkLabel(frame_izq, text="Código MiniLang", font=("Consolas", 14)).pack(pady=5)
entrada = ctk.CTkTextbox(frame_izq, font=("Consolas", 13), wrap="none")
entrada.pack(fill="both", expand=True, padx=5)
entrada.insert("1.0", 'entero edad = 25;\nsi (edad > 18) {\n    texto msg = "adulto";\n}')

# botones
frame_btn = ctk.CTkFrame(frame_izq, fg_color="transparent")
frame_btn.pack(pady=10, fill="x", padx=5)

ctk.CTkButton(frame_btn, text="Léxico", command=analizar_lexico,
              font=("Arial", 14), height=40).pack(side="left", expand=True, fill="x", padx=(0, 5))

ctk.CTkButton(frame_btn, text="Sintáctico", command=analizar_sintaxis,
              font=("Arial", 14), height=40, fg_color="#455A64",
              hover_color="#37474F").pack(side="right", expand=True, fill="x", padx=(5, 0))

# tabla de resultados
frame_der = ctk.CTkFrame(app)
frame_der.pack(side="right", fill="both", expand=True, padx=10, pady=10)

titulo_resultado = ctk.CTkLabel(frame_der, text="Resultados", font=("Arial", 14))
titulo_resultado.pack(pady=5)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background="#2b2b2b", foreground="white",
                fieldbackground="#2b2b2b", font=("Consolas", 12), rowheight=28)
style.configure("Treeview.Heading", background="#1a1a2e", foreground="white",
                font=("Arial", 12, "bold"))

tabla = ttk.Treeview(frame_der, columns=("#", "Tipo", "Valor"), show="headings")
tabla.heading("#", text="#")
tabla.heading("Tipo", text="Tipo")
tabla.heading("Valor", text="Valor")
tabla.column("#", width=40, anchor="center")
tabla.column("Tipo", width=140, anchor="center")
tabla.column("Valor", width=160, anchor="center")
tabla.pack(fill="both", expand=True, padx=5, pady=5)

app.mainloop()
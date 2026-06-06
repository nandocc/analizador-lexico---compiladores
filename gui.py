import customtkinter as ctk
import tkinter.ttk as ttk
import subprocess
import os
import sys

# para encontrar analizador.exe cuando se empaqueta como .exe
if getattr(sys, 'frozen', False):
    BASE = sys._MEIPASS
else:
    BASE = os.path.dirname(os.path.abspath(__file__))

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Analizador Léxico - MiniLang")
app.geometry("900x600")

# basicamente colores por tipo de token
COLORES = {
    "RESERVADA": "#4FC3F7", "TIPO": "#81C784",
    "IDENTIFICADOR": "#FFFFFF", "NUM_ENTERO": "#FFB74D",
    "NUM_DECIMAL": "#FFB74D", "CADENA": "#F48FB1",
    "OPERADOR": "#CE93D8", "SIMBOLO": "#B0BEC5", "ERROR": "#EF5350",
}

def analizar():
    codigo = entrada.get("1.0", "end")
    os.makedirs("output", exist_ok=True)
    with open("output/codigo.txt", "w") as f:
        f.write(codigo)

    subprocess.run([os.path.join(BASE, "analizador.exe"), "output/codigo.txt", "output/tokens.txt"],
                   capture_output=True)

    tabla.delete(*tabla.get_children())

    if not os.path.exists("output/tokens.txt"):
        return

    with open("output/tokens.txt", "r") as f:
        for i, linea in enumerate(f.readlines()):
            linea = linea.strip()
            if "," not in linea:
                continue
            tipo, valor = linea.split(",", 1)
            tabla.insert("", "end", values=(i+1, tipo, valor), tags=(tipo,))
            tabla.tag_configure(tipo, foreground=COLORES.get(tipo, "#FFF"))

# entrada del codigo
frame_izq = ctk.CTkFrame(app)
frame_izq.pack(side="left", fill="both", expand=True, padx=10, pady=10)

ctk.CTkLabel(frame_izq, text="Código MiniLang", font=("Consolas", 14)).pack(pady=5)
entrada = ctk.CTkTextbox(frame_izq, font=("Consolas", 13), wrap="none")
entrada.pack(fill="both", expand=True, padx=5)
entrada.insert("1.0", 'entero edad = 25;\nsi (edad > 18) {\n    texto msg = "adulto";\n}')

ctk.CTkButton(frame_izq, text="Analizar", command=analizar,
              font=("Arial", 14), height=40).pack(pady=10)

# tabla de tokens
frame_der = ctk.CTkFrame(app)
frame_der.pack(side="right", fill="both", expand=True, padx=10, pady=10)

ctk.CTkLabel(frame_der, text="Tokens detectados", font=("Arial", 14)).pack(pady=5)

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
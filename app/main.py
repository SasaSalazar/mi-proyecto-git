import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk
import threading
from flask import Flask, jsonify

# --- Configuración Flask ---
app = Flask(__name__)

# --- Conexión a la base de datos ---
conn = sqlite3.connect("usuarios.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS usuarios (
    codigo INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    correo TEXT NOT NULL,
    telefono TEXT,
    carrera TEXT,
    materia TEXT
)
''')
conn.commit()

# --- Funciones CRUD ---
def insertar():
    nombre = entry_nombre.get()
    correo = entry_correo.get()
    telefono = entry_telefono.get()
    carrera = entry_carrera.get()
    materia = entry_materia.get()

    if not nombre or not correo:
        messagebox.showwarning("Campos requeridos", "Nombre y correo son obligatorios")
        return

    cursor.execute("INSERT INTO usuarios (nombre, correo, telefono, carrera, materia) VALUES (?, ?, ?, ?, ?)",
                   (nombre, correo, telefono, carrera, materia))
    conn.commit()
    messagebox.showinfo("Éxito", "Usuario agregado correctamente")
    limpiar_campos()
    listar()

def listar():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM usuarios")
    for row in cursor.fetchall():
        tree.insert("", "end", values=row)

def eliminar():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Atención", "Seleccione un usuario para eliminar")
        return

    codigo = tree.item(selected[0])["values"][0]
    cursor.execute("DELETE FROM usuarios WHERE codigo=?", (codigo,))
    conn.commit()
    listar()
    messagebox.showinfo("Eliminado", "Usuario eliminado correctamente")

def editar():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Atención", "Seleccione un usuario para editar")
        return

    codigo = tree.item(selected[0])["values"][0]
    nombre = entry_nombre.get()
    correo = entry_correo.get()
    telefono = entry_telefono.get()
    carrera = entry_carrera.get()
    materia = entry_materia.get()

    cursor.execute("""UPDATE usuarios
                      SET nombre=?, correo=?, telefono=?, carrera=?, materia=?
                      WHERE codigo=?""",
                   (nombre, correo, telefono, carrera, materia, codigo))
    conn.commit()
    listar()
    messagebox.showinfo("Actualizado", "Usuario actualizado correctamente")

def limpiar_campos():
    entry_nombre.delete(0, tk.END)
    entry_correo.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    entry_carrera.delete(0, tk.END)
    entry_materia.delete(0, tk.END)

# --- API Flask ---
@app.route('/api/users', methods=['GET'])
def get_users():
    cursor.execute("SELECT * FROM usuarios")
    rows = cursor.fetchall()
    usuarios = []
    for row in rows:
        usuarios.append({
            "codigo": row[0],
            "nombre": row[1],
            "correo": row[2],
            "telefono": row[3],
            "carrera": row[4],
            "materia": row[5]
        })
    return jsonify(usuarios)

def run_flask():
    app.run(debug=True, host="0.0.0.0", port=5000, use_reloader=False)

# --- Interfaz gráfica ---
ventana = tk.Tk()
ventana.title("Gestión de Usuarios")
ventana.geometry("800x600")

frame_form = tk.Frame(ventana)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Nombre:").grid(row=0, column=0)
entry_nombre = tk.Entry(frame_form)
entry_nombre.grid(row=0, column=1)

tk.Label(frame_form, text="Correo:").grid(row=1, column=0)
entry_correo = tk.Entry(frame_form)
entry_correo.grid(row=1, column=1)

tk.Label(frame_form, text="Teléfono:").grid(row=2, column=0)
entry_telefono = tk.Entry(frame_form)
entry_telefono.grid(row=2, column=1)

tk.Label(frame_form, text="Carrera:").grid(row=3, column=0)
entry_carrera = tk.Entry(frame_form)
entry_carrera.grid(row=3, column=1)

tk.Label(frame_form, text="Materia:").grid(row=4, column=0)
entry_materia = tk.Entry(frame_form)
entry_materia.grid(row=4, column=1)

tk.Button(frame_form, text="Agregar", command=insertar).grid(row=5, column=0, pady=5)
tk.Button(frame_form, text="Editar", command=editar).grid(row=5, column=1, pady=5)
tk.Button(frame_form, text="Eliminar", command=eliminar).grid(row=5, column=2, pady=5)
tk.Button(frame_form, text="Listar", command=listar).grid(row=5, column=3, pady=5)

# Tabla de usuarios
tree = ttk.Treeview(ventana, columns=("Código", "Nombre", "Correo", "Teléfono", "Carrera", "Materia"), show="headings")
for col in ("Código", "Nombre", "Correo", "Teléfono", "Carrera", "Materia"):
    tree.heading(col, text=col)
tree.pack(pady=10, fill="both", expand=True)

listar()

# --- Ejecutar Flask en hilo separado ---
flask_thread = threading.Thread(target=run_flask)
flask_thread.daemon = True
flask_thread.start()

ventana.mainloop()


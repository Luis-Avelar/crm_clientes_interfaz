import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from utils import cargar_clientes, guardar_clientes

def cargar_tabla():
    for row in tabla.get_children():
        tabla.delete(row)

    clientes = cargar_clientes()

    for i, c in enumerate(clientes):
        tabla.insert("", "end", iid=i, values=(c["nombre"], c["telefono"], c["correo"]))

def agregar():
    nombre = entry_nombre.get()
    telefono = entry_telefono.get()
    correo = entry_correo.get()

    if not nombre:
        messagebox.showerror("Error", "Nombre obligatorio")
        return

    clientes = cargar_clientes()
    clientes.append({
        "nombre": nombre,
        "telefono": telefono,
        "correo": correo
    })

    guardar_clientes(clientes)
    cargar_tabla()
    limpiar_campos()

def eliminar():
    selected = tabla.selection()

    if not selected:
        messagebox.showerror("Error", "Selecciona un cliente")
        return

    index = int(selected[0])
    clientes = cargar_clientes()

    confirm = messagebox.askyesno("Confirmar", "¿Eliminar cliente?")
    if confirm:
        clientes.pop(index)
        guardar_clientes(clientes)
        cargar_tabla()

def seleccionar(event):
    selected = tabla.selection()

    if selected:
        index = int(selected[0])
        clientes = cargar_clientes()
        cliente = clientes[index]

        entry_nombre.delete(0, tk.END)
        entry_nombre.insert(0, cliente["nombre"])

        entry_telefono.delete(0, tk.END)
        entry_telefono.insert(0, cliente["telefono"])

        entry_correo.delete(0, tk.END)
        entry_correo.insert(0, cliente["correo"])

def editar():
    selected = tabla.selection()

    if not selected:
        messagebox.showerror("Error", "Selecciona un cliente")
        return

    index = int(selected[0])
    clientes = cargar_clientes()

    clientes[index] = {
        "nombre": entry_nombre.get(),
        "telefono": entry_telefono.get(),
        "correo": entry_correo.get()
    }

    guardar_clientes(clientes)
    cargar_tabla()
    limpiar_campos()

def limpiar_campos():
    entry_nombre.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    entry_correo.delete(0, tk.END)

ventana = tk.Tk()
ventana.title("CRM Clientes PRO")
ventana.geometry("500x400")

frame_inputs = tk.Frame(ventana)
frame_inputs.pack(pady=10)

tk.Label(frame_inputs, text="Nombre").grid(row=0, column=0)
entry_nombre = tk.Entry(frame_inputs)
entry_nombre.grid(row=0, column=1)

tk.Label(frame_inputs, text="Teléfono").grid(row=1, column=0)
entry_telefono = tk.Entry(frame_inputs)
entry_telefono.grid(row=1, column=1)

tk.Label(frame_inputs, text="Correo").grid(row=2, column=0)
entry_correo = tk.Entry(frame_inputs)
entry_correo.grid(row=2, column=1)

frame_botones = tk.Frame(ventana)
frame_botones.pack()

tk.Button(frame_botones, text="Agregar", command=agregar).grid(row=0, column=0, padx=5)
tk.Button(frame_botones, text="Editar", command=editar).grid(row=0, column=1, padx=5)
tk.Button(frame_botones, text="Eliminar", command=eliminar).grid(row=0, column=2, padx=5)

tabla = ttk.Treeview(ventana, columns=("Nombre", "Teléfono", "Correo"), show="headings")

tabla.heading("Nombre", text="Nombre")
tabla.heading("Teléfono", text="Teléfono")
tabla.heading("Correo", text="Correo")

tabla.pack(fill=tk.BOTH, expand=True)

tabla.bind("<<TreeviewSelect>>", seleccionar)

cargar_tabla()

ventana.mainloop()
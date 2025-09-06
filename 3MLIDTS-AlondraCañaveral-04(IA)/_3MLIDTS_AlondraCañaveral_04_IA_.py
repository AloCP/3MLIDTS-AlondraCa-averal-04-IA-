import tkinter as tk
from tkinter import messagebox, scrolledtext
import os

RUTA_ARCHIVO = "C:\\Users\\alond_jwif9c0\\Downloads\\Datos.txt"

def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def validar_campos():
    if not tbNombre.get() or not tbApellidos.get() or not tbEdad.get() or not tbEstatura.get() or not tbTelefono.get():
        messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
        return False
    if not tbEdad.get().isdigit():
        messagebox.showerror("Error", "La edad debe ser un numero.")
        return False
    if not tbTelefono.get().isdigit():
        messagebox.showerror("Error", "El telefono debe ser un numero.")
        return False
    try:
        float(tbEstatura.get())
    except ValueError:
        messagebox.showerror("Error", "La estatura debe ser un numero decimal.")
        return False
    if var_genero.get() not in (1, 2):
        messagebox.showwarning("Advertencia", "Debe seleccionar un genero.")
        return False
    return True

def guardar_valores():
    if not validar_campos():
        return

    genero = "Hombre" if var_genero.get() == 1 else "Mujer"
    datos = f"Nombres: {tbNombre.get()}\nApellidos: {tbApellidos.get()}\nEdad: {tbEdad.get()} anios\nEstatura: {tbEstatura.get()} m\nTelefono: {tbTelefono.get()}\nGenero: {genero}"

    with open(RUTA_ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n\n")

    messagebox.showinfo("Informacion", "Datos guardados con exito.")
    limpiar_campos()

def mostrar_registros():
    if not os.path.exists(RUTA_ARCHIVO):
        messagebox.showinfo("Informacion", "No hay registros para mostrar.")
        return

    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()

    txtRegistros.delete(1.0, tk.END)
    txtRegistros.insert(tk.END, contenido)

def eliminar_registros():
    if os.path.exists(RUTA_ARCHIVO):
        os.remove(RUTA_ARCHIVO)
        txtRegistros.delete(1.0, tk.END)
        messagebox.showinfo("Eliminado", "Todos los registros han sido eliminados.")
    else:
        messagebox.showinfo("Informacion", "El archivo ya esta vacio o no existe.")


ventana = tk.Tk()
ventana.geometry("600x700")
ventana.title("Formulario de Registro v2.0")

var_genero = tk.IntVar()

frame_formulario = tk.Frame(ventana)
frame_formulario.pack(pady=10)

campos = [
    ("Nombres:", "tbNombre"),
    ("Apellidos:", "tbApellidos"),
    ("Telefono:", "tbTelefono"),
    ("Edad:", "tbEdad"),
    ("Estatura (m):", "tbEstatura")
]

entries = {}

for i, (etiqueta, nombre_var) in enumerate(campos):
    lbl = tk.Label(frame_formulario, text=etiqueta)
    lbl.grid(row=i, column=0, sticky="e", pady=5, padx=5)
    entry = tk.Entry(frame_formulario, width=30)
    entry.grid(row=i, column=1, pady=5, padx=5)
    entries[nombre_var] = entry

tbNombre = entries["tbNombre"]
tbApellidos = entries["tbApellidos"]
tbTelefono = entries["tbTelefono"]
tbEdad = entries["tbEdad"]
tbEstatura = entries["tbEstatura"]

lblGenero = tk.Label(frame_formulario, text="Genero:")
lblGenero.grid(row=5, column=0, sticky="e", pady=5)
rbHombre = tk.Radiobutton(frame_formulario, text="Hombre", variable=var_genero, value=1)
rbHombre.grid(row=5, column=1, sticky="w")
rbMujer = tk.Radiobutton(frame_formulario, text="Mujer", variable=var_genero, value=2)
rbMujer.grid(row=6, column=1, sticky="w")

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

btnGuardar = tk.Button(frame_botones, text="Guardar", width=20, command=guardar_valores)
btnGuardar.grid(row=0, column=0, padx=10, pady=5)

btnBorrar = tk.Button(frame_botones, text="Limpiar campos", width=20, command=limpiar_campos)
btnBorrar.grid(row=0, column=1, padx=10, pady=5)

btnMostrar = tk.Button(frame_botones, text="Mostrar registros", width=20, command=mostrar_registros)
btnMostrar.grid(row=1, column=0, padx=10, pady=5)

btnEliminar = tk.Button(frame_botones, text="Eliminar registros", width=20, command=eliminar_registros)
btnEliminar.grid(row=1, column=1, padx=10, pady=5)

txtRegistros = scrolledtext.ScrolledText(ventana, width=70, height=15)
txtRegistros.pack(pady=10)

# Iniciar loop
ventana.mainloop()

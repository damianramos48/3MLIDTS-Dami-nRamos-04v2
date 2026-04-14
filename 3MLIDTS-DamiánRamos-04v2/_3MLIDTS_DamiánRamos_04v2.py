import tkinter as tk
from tkinter import messagebox
import re
import mysql.connector
import os

# ------------------ MYSQL ------------------
def insertarRegistro(nombres, apellidos, edad, estatura, telefono, genero):
    try:
        conexion = mysql.connector.connect(
            host="127.0.0.1",
            port="3306",
            user="root",
            password="1234",
            database="Programacion_Avanzada"
        )

        cursor = conexion.cursor()

        query = "INSERT INTO registros (Nombre, Apellidos, Edad, Estatura, Telefono, Genero) VALUES (%s, %s, %s, %s, %s, %s)"
        valores = (nombres, apellidos, edad, estatura, telefono, genero)

        cursor.execute(query, valores)
        conexion.commit()

        cursor.close()
        conexion.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Error MySQL", f"{err}")

# ------------------ VALIDACIONES ------------------
def EnteroValido(valor):
    try:
        int(valor)
        return True
    except ValueError:
        messagebox.showerror("Error Edad", "Valor de edad incorrecto")
        return False

def DecimalValido(valor):
    try:
        float(valor)
        return True
    except ValueError:
        messagebox.showerror("Error Estatura", "Valor de estatura incorrecto")
        return False

def TelefonoValido(valor):
    if valor.isdigit() and len(valor) == 10:
        return True
    messagebox.showerror("Error Teléfono", "Debe tener 10 dígitos")
    return False

def TextoValido(valor):
    if re.match("^[a-zA-Z\\s]+$", valor):
        return True
    messagebox.showerror("Error Texto", "Solo letras permitidas")
    return False

# ------------------ BOTONES ------------------
def borrar():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    rbSeleccionGenero.set(0)

def guardar():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    tel = tbTelefono.get()
    estatura = tbEstatura.get()

    genero = ""
    if rbSeleccionGenero.get() == 1:
        genero = "Masculino"
    elif rbSeleccionGenero.get() == 2:
        genero = "Femenino"
    elif rbSeleccionGenero.get() == 3:
        genero = "No Definido"

    if genero == "":
        messagebox.showerror("Error", "Selecciona un género")
        return

    if (EnteroValido(edad) and DecimalValido(estatura) and TelefonoValido(tel)
        and TextoValido(nombres) and TextoValido(apellidos)):

        datos = f"Nombre: {nombres}\nApellidos: {apellidos}\nEdad: {edad}\nTelefono: {tel}\nEstatura: {estatura}\nGenero: {genero}"

        try:
            # RUTA CORRECTA
            ruta = "C:/Users/damia/OneDrive/Documentos/PythonDatos/datos_guardados.txt"
            os.makedirs(os.path.dirname(ruta), exist_ok=True)

            with open(ruta, "a") as archivo:
                archivo.write(datos + "\n\n")

            insertarRegistro(nombres, apellidos, edad, estatura, tel, genero)

            messagebox.showinfo("Información", "Datos guardados correctamente\n\n" + datos)

        except Exception as e:
            messagebox.showerror("Error", "Error al guardar archivo: " + str(e))
    else:
        messagebox.showerror("Error", "Algunos campos son incorrectos")

# ------------------ INTERFAZ ------------------
ventana = tk.Tk()
ventana.title("Formulario de Registro")
ventana.geometry("350x550")
ventana.configure(bg="pink")

rbSeleccionGenero = tk.IntVar()

tk.Label(ventana, text="Nombre:", font=("Segoe UI", 14, "bold")).pack(pady=5)
tbNombre = tk.Entry(ventana, width=35, justify="center")
tbNombre.pack()

tk.Label(ventana, text="Apellidos:", font=("Segoe UI", 14, "bold")).pack(pady=5)
tbApellidos = tk.Entry(ventana, width=35, justify="center")
tbApellidos.pack()

tk.Label(ventana, text="Edad:", font=("Segoe UI", 14, "bold")).pack(pady=5)
tbEdad = tk.Entry(ventana, width=10, justify="center")
tbEdad.pack()

tk.Label(ventana, text="Estatura:", font=("Segoe UI", 14, "bold")).pack(pady=5)
tbEstatura = tk.Entry(ventana, width=15, justify="center")
tbEstatura.pack()

tk.Label(ventana, text="Teléfono:", font=("Segoe UI", 14, "bold")).pack(pady=5)
tbTelefono = tk.Entry(ventana, width=35, justify="center")
tbTelefono.pack()

gb = tk.LabelFrame(ventana, text="Seleccione un Género")
gb.pack(pady=10)

tk.Radiobutton(gb, text="Masculino", variable=rbSeleccionGenero, value=1).grid(row=0, column=0)
tk.Radiobutton(gb, text="Femenino", variable=rbSeleccionGenero, value=2).grid(row=0, column=1)
tk.Radiobutton(gb, text="No Definido", variable=rbSeleccionGenero, value=3).grid(row=0, column=2)

frameBotones = tk.Frame(ventana)
frameBotones.pack(pady=10)

tk.Button(frameBotones, text="Guardar", command=guardar, width=10).grid(row=0, column=0, padx=10)
tk.Button(frameBotones, text="Borrar", command=borrar, width=10).grid(row=0, column=1, padx=10)

ventana.mainloop()
# from tkinter import *
# from tkinter import ttk
# root = Tk()
# frm = ttk.Frame(root, padding=100)
# frm.grid()
# ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
# ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)
# root.mainloop()

# import tkinter as tk

# # Crear la ventana principal
# ventana = tk.Tk()
# ventana.title("2048: andrés")
# ventana.geometry("300x300")  # Tamaño de la ventana

# # Crear una etiqueta con el texto a mostrar
# etiqueta = tk.Label(ventana, text="¡Hola, este es un texto en Tkinter!")
# etiqueta.pack(pady=20)  # Empaquetar y agregar un poco de espacio vertical

# # Ejecutar el bucle principal de la ventana
# ventana.mainloop()

# import tkinter as tk

# # Función que se ejecuta al presionar el botón
# def mostrar_saludo():
#     nombre = entrada.get()
#     saludo = f"¡Hola, {nombre}!"
#     etiqueta_resultado.config(text=saludo)

# # Crear ventana principal
# ventana = tk.Tk()
# ventana.title("Ventana Interactiva")
# ventana.geometry("300x200")

# # Etiqueta de instrucciones
# etiqueta = tk.Label(ventana, text="Escribe tu nombre:")
# etiqueta.pack(pady=5)

# # Caja de texto (entrada)
# entrada = tk.Entry(ventana)
# entrada.pack(pady=5)

# # Botón que activa la función
# boton = tk.Button(ventana, text="Saludar", command=mostrar_saludo)
# boton.pack(pady=5)

# # Etiqueta donde se muestra el resultado
# etiqueta_resultado = tk.Label(ventana, text="")
# etiqueta_resultado.pack(pady=10)

# # Ejecutar bucle principal
# ventana.mainloop()

# import tkinter as tk

# class App(tk.Frame):
#     def __init__(self, master):
#         super().__init__(master)
#         self.pack()

#         self.entrythingy = tk.Entry()
#         self.entrythingy.pack()

#         # Create the application variable.
#         self.contents = tk.StringVar()
#         # Set it to some value.
#         self.contents.set("this is a variable")
#         # Tell the entry widget to watch this variable.
#         self.entrythingy["textvariable"] = self.contents

#         # Define a callback for when the user hits return.
#         # It prints the current value of the variable.
#         self.entrythingy.bind('<Key-Return>',
#                              self.print_contents)

#     def print_contents(self, event):
#         print("Hi. The current entry content is:",
#               self.contents.get())

# root = tk.Tk()
# myapp = App(root)
# myapp.mainloop()

# import tkinter as tk
# import time

# def actualizar_texto(ventana, etiqueta, texto):
#     etiqueta.config(text=texto)
#     ventana.update()  # Opcional: actualiza la ventana después de modificar el texto

# def main():
#     ventana = tk.Tk()
#     ventana.title("Ventana Actualizable")

#     etiqueta = tk.Label(ventana, text="Texto inicial", font=("Helvetica", 20))
#     etiqueta.pack(pady=20)

#     # Simular actualizaciones
#     contador = 0
#     while True:
#         contador += 1
#         texto_actualizado = f"Contador: {contador}"
#         actualizar_texto(ventana, etiqueta, texto_actualizado)
#         time.sleep(1) # Esperar 1 segundo

#     ventana.mainloop()

# if __name__ == "__main__":
#     main()

import tkinter as tk
import time

def actualizar_texto():
    texto_actualizado = f"La hora actual es: {time.strftime('%H:%M:%S')}"
    etiqueta.config(text=texto_actualizado)
    ventana.after(1000, actualizar_texto)

def actualizar_texto_con_boton():
    texto_actualizado = f"Has pulsado el botón a las: {time.strftime('%H:%M:%S')}"
    etiqueta.config(text=texto_actualizado)

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Ejemplo de actualización de texto")

# Crear una etiqueta para mostrar el texto
etiqueta = tk.Label(ventana, text="Texto inicial")
etiqueta.pack(pady=20)

# Crear un botón para actualizar el texto
boton = tk.Button(ventana, text="Actualizar con botón", command=actualizar_texto_con_boton)
boton.pack()

# Llamar a la función para actualizar el texto de forma periódica (cada segundo)
#ventana.after(1000, actualizar_texto)

# Iniciar el bucle principal de Tkinter
ventana.mainloop()

import tkinter as tk
import numpy as np

class ArrayApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mostrar arreglo NumPy")
        
        # Crear un arreglo inicial
        self.array = np.random.randint(0, 10, (3, 3))

        # Etiqueta para mostrar el arreglo
        self.label = tk.Label(root, text=self.array_str(), font=("Courier", 46))
        self.label.pack(pady=20)

        # Botón para actualizar el arreglo
        self.button = tk.Button(root, text="Actualizar arreglo", command=self.update_array)
        self.button.pack(pady=10)

    def array_str(self):
        return str(self.array)

    def update_array(self):
        # Generar un nuevo arreglo aleatorio
        self.array = np.random.randint(0, 10, (3, 3))
        self.label.config(text=self.array_str())

# Crear la ventana principal
root = tk.Tk()
app = ArrayApp(root)
root.mainloop()

# -*- coding: utf-8 -*-

import numpy as np
import random as rdm
import tkinter as tk

class App2048:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("2048 – Andrés")
        self.ventana.resizable(False, False)

        self.size = 4                      # ← 4x4 estándar
        self.board = np.zeros((self.size, self.size), dtype=int)
        self.spawn()                       # dos números iniciales
        self.spawn()

        self.label = tk.Label(ventana, font=("Courier", 18), justify="left")
        self.label.pack(padx=10, pady=10)

        frame = tk.Frame(ventana)
        frame.pack()

        tk.Button(frame, text="↑", width=6, command=self.move_up).grid(row=0, column=1)
        tk.Button(frame, text="←", width=6, command=self.move_left).grid(row=1, column=0)
        tk.Button(frame, text="→", width=6, command=self.move_right).grid(row=1, column=2)
        tk.Button(frame, text="↓", width=6, command=self.move_down).grid(row=2, column=1)
        tk.Button(frame, text="Salir", width=6, command=ventana.destroy).grid(row=1, column=1)

        self.draw()

    # ---------------- utilidades de juego ----------------
    def spawn(self):
        empties = list(zip(*np.where(self.board == 0)))
        if empties:
            i, j = rdm.choice(empties)
            self.board[i, j] = rdm.choices([2, 4], weights=[0.9, 0.1])[0]

    def compress_line(self, line):
        """Devuelve (línea comprimida, ha_cambiado)"""
        new = [n for n in line if n != 0]
        for i in range(len(new)-1):
            if new[i] and new[i] == new[i+1]:
                new[i] *= 2
                new[i+1] = 0
        new = [n for n in new if n != 0]
        changed = new != list(line)
        return np.array(new + [0]*(self.size-len(new))), changed

    def move(self, mat):
        changed = False
        for i in range(self.size):
            line, c = self.compress_line(mat[i])
            mat[i] = line
            changed = changed or c
        return changed

    # -------------- handlers de botones ------------------
    def move_left(self):
        if self.move(self.board):
            self.spawn()
            self.draw()

    def move_right(self):
        if self.move(np.fliplr(self.board)):
            self.board = np.fliplr(self.board)
            self.spawn()
            self.draw()

    def move_up(self):
        if self.move(self.board.T):
            self.board = self.board.T
            self.spawn()
            self.draw()

    def move_down(self):
        if self.move(np.fliplr(self.board.T)):
            self.board = np.fliplr(self.board.T)
            self.spawn()
            self.draw()

    # ------------------------ UI -------------------------
    def draw(self):
        texto = "\n".join(" ".join(f"{n:4}" if n else "   ." for n in fila) for fila in self.board)
        self.label.config(text=texto)

root = tk.Tk()
App2048(root)
root.mainloop()

import tkinter as tk
import numpy as np
import random as rdm


class App2048:
    """2048 8×8: interfaz limpia, sólo números visibles (celdas vacías en blanco)"""

    SIDE = 8                      # tamaño del tablero
    FONT = ("Helvetica", 14, "bold")

    def __init__(self, master: tk.Tk):
        self.master = master
        master.title("2048 – Andrés")
        master.resizable(False, False)

        # ─── Estado del juego ─────────────────────────────────────────────
        self.board = np.zeros((self.SIDE, self.SIDE), dtype=int)

        # ─── Encabezado ───────────────────────────────────────────────────
        tk.Label(master,
                 text=f"¡Juego 2048! Tablero {self.SIDE}×{self.SIDE}",
                 font=("Courier", 16)).pack(pady=8)

        # ─── Cuadrícula ──────────────────────────────────────────────────
        self.board_frame = tk.Frame(master, bg="#bbada0", bd=4, relief="ridge")
        self.board_frame.pack()

        self.cells: list[list[tk.Label]] = []
        for i in range(self.SIDE):
            fila = []
            for j in range(self.SIDE):
                lbl = tk.Label(self.board_frame,
                               width=4, height=2,
                               font=self.FONT,
                               bg="#cdc1b4", fg="#776e65",
                               bd=2, relief="ridge")
                lbl.grid(row=i, column=j, padx=2, pady=2, sticky="nsew")
                fila.append(lbl)
            self.cells.append(fila)

        # ─── Botones de control ──────────────────────────────────────────
        btnf = tk.Frame(master); btnf.pack(pady=8)
        tk.Button(btnf, text="↑", width=4, command=self.move_up).grid(row=0, column=1)
        tk.Button(btnf, text="←", width=4, command=self.move_left).grid(row=1, column=0)
        tk.Button(btnf, text="→", width=4, command=self.move_right).grid(row=1, column=2)
        tk.Button(btnf, text="↓", width=4, command=self.move_down).grid(row=2, column=1)

        tk.Button(master, text="Salir", command=master.destroy).pack(pady=4)

        # ─── Comienza el juego ───────────────────────────────────────────
        self.spawn()
        self.draw()

    # ════════════════════════════════════════════════════════════════════
    # Lógica del juego
    # ════════════════════════════════════════════════════════════════════
    def spawn(self) -> None:
        """Añade un 2 (90 %) o 4 (10 %) en una celda vacía."""
        empties = list(zip(*np.where(self.board == 0)))
        if empties:
            i, j = rdm.choice(empties)
            self.board[i, j] = rdm.choices([2, 4], [0.9, 0.1])[0]

    @staticmethod
    def _compress_and_merge(row: list[int]) -> list[int]:
        """Devuelve la fila desplazada a la izquierda y con fusiones."""
        row = [x for x in row if x]
        out, i = [], 0
        while i < len(row):
            if i + 1 < len(row) and row[i] == row[i + 1]:
                out.append(row[i] * 2)
                i += 2
            else:
                out.append(row[i])
                i += 1
        out.extend([0] * (App2048.SIDE - len(out)))
        return out

    def _move_left_logic(self) -> bool:
        """Aplica _compress_and_merge a cada fila; devuelve si cambió."""
        new = np.zeros_like(self.board)
        changed = False
        for r in range(self.SIDE):
            merged = self._compress_and_merge(list(self.board[r]))
            if not np.array_equal(merged, self.board[r]):
                changed = True
            new[r] = merged
        if changed:
            self.board = new
            self.spawn()
        return changed

    # ─── Movimientos públicos ───────────────────────────────────────────
    def move_left(self):
        if self._move_left_logic():
            self.draw()

    def move_right(self):
        self.board = np.fliplr(self.board)
        moved = self._move_left_logic()
        self.board = np.fliplr(self.board)
        if moved:
            self.draw()

    def move_up(self):
        self.board = self.board.T
        moved = self._move_left_logic()
        self.board = self.board.T
        if moved:
            self.draw()

    def move_down(self):
        self.board = np.flipud(self.board.T)
        moved = self._move_left_logic()
        self.board = np.flipud(self.board).T
        if moved:
            self.draw()

    # ════════════════════════════════════════════════════════════════════
    # Interfaz
    # ════════════════════════════════════════════════════════════════════
    def draw(self) -> None:
        """Actualiza las etiquetas para reflejar el estado de board."""
        for i in range(self.SIDE):
            for j in range(self.SIDE):
                val = self.board[i, j]
                lbl = self.cells[i][j]
                lbl.config(text=str(val) if val else "")


if __name__ == "__main__":
    root = tk.Tk()
    App2048(root)
    root.mainloop()

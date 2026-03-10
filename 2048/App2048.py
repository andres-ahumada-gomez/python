#Juego 2048 creado por Andrés Ahumada Gómez, el 9 de junio del 25
# _*_ coding: utf-8 _*_

import numpy as np
import random as rdm
import tkinter as tk

class App2048:
    def __init__(self,ventana):

        self.ventana=ventana
        self.ventana.title("2048: andrés")
        self.ventana.geometry("360x570")
        self.ventana.resizable(False, False)

        self.size=4

        self.punt=0

        self.Tablero = np.zeros((self.size,self.size))

        self.intro=tk.Label(ventana, text=f"¡Este es el juego de 2048!\nPara ganar tienes que \nconseguir 2048 en una casilla\n en este tablero de {self.size}x{self.size}.",font=("Courier",18,"bold"))
        self.intro.pack(pady=20)
        self.genera_numero()

        self.tableron = tk.Frame(ventana, bg="#c92006", bd=4, relief="ridge")
        self.tableron.pack(pady=20)

        self.cells: list[list[tk.Label]] = []
        for i in range(self.size):
            fila = []
            for j in range(self.size):
                if self.Tablero[i][j]==0:
                    lbl = tk.Label(self.tableron,
                                   width=4, height=2,
                                   font=("Courier",14,"bold"),
                                   bg="#decd0e", fg="#3B3737",
                                   bd=2, relief="ridge")
                    lbl.grid(row=i, column=j, padx=1, pady=1, sticky="nsew")
                    fila.append(lbl)
                else:
                    lbl = tk.Label(self.tableron,
                                   width=4, height=2,
                                   font="Courier",
                                   bg="#decd0e", fg="#3B3737",
                                   bd=2, relief="ridge",text=str(int(self.Tablero[i][j])))
                    lbl.grid(row=i, column=j, padx=1, pady=1, sticky="nsew")
                    lbl.config(font=("Courier",14,"bold"))
                    fila.append(lbl)
            self.cells.append(fila)

        #self.tablerin=tk.Label(ventana,text=str(self.Tablero))
        #self.tablerin.pack(pady=10)

        self.botones=tk.Frame(self.ventana)
        self.botones.pack(pady=20)

        self.boton_izq=tk.Button(self.botones, text="←",command=self.actualizar_izquierda).grid(column=0, row=1)
        self.boton_der=tk.Button(self.botones, text="→",command=self.actualizar_derecha).grid(column=2, row=1)
        self.boton_arr=tk.Button(self.botones, text="↑",command=self.actualizar_arriba).grid(column=1, row=0)
        self.boton_aba=tk.Button(self.botones, text="↓",command=self.actualizar_abajo).grid(column=1, row=2)
        
        self.puntuacion=tk.Label(self.botones,text="0")
        self.puntuacion.grid(column=1,row=1)
        self.actualiza_puntuacion()

        

        self.salir=tk.Frame(self.ventana)
        self.salir.pack(pady=20)
        self.boton_salir=tk.Button(self.salir, text="Salir",command=self.ventana.destroy).grid(column=1,row=0)

        self.mensaje_ganador=tk.Frame(self.ventana)
        self.mensaje_ganador.pack(pady=20)
    
        self.mensaje=tk.Label(self.mensaje_ganador,text="Jugando a tope")
        self.mensaje.pack()


    def actualiza_puntuacion(self):
        self.puntuacion.config(text=str(int(self.Tablero.max())))
    
    def actualiza_ganador(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.Tablero[i][j]==2048:
                    self.mensaje.config(text="¡Has ganado!",font=("Courier",24,"bold"),fg="#c92006")
    
    def genera_numero(self):
        self.posiciones=[]
        for i in range(self.Tablero.shape[1]):
            for j in range(self.Tablero.shape[1]):
                if self.Tablero[i,j]==0:
                    self.posiciones.append((i,j))
        if len(self.posiciones)>0:
            N=rdm.randint(0,len(self.posiciones)-1)
            dos_o_cuatro=rdm.sample([2,4],1)[0]
            self.posicion=self.posiciones[N]
            self.Tablero[self.posicion[0],self.posicion[1]]=dos_o_cuatro
        

    def mueve_izquierda(self):
        for k in range(self.Tablero.shape[1]):
            i=0
            while i<len(self.Tablero[k])-1:
                if self.Tablero[k][i]==self.Tablero[k][i+1]:
                    self.Tablero[k][i]*=2
                    self.Tablero[k][i+1]=0
                    i+=2
                else:
                    i+=1
            z=1
            while z<len(self.Tablero[k]):
                for j in range(len(self.Tablero[k])-1):
                    if self.Tablero[k][j]==0 and self.Tablero[k][j+1]!=0:
                        self.Tablero[k][j]=self.Tablero[k][j+1]
                        self.Tablero[k][j+1]=0
                z+=1
        self.genera_numero()
        self.actualiza_puntuacion()
        self.actualiza_ganador()

    def mueve_derecha(self):
        self.Tablero=np.flip(self.Tablero,axis=1)
        self.mueve_izquierda()
        self.Tablero=np.flip(self.Tablero,axis=1)
        self.actualiza_puntuacion()
        self.actualiza_ganador()

    def mueve_arriba(self):
        self.Tablero=self.Tablero.T
        self.mueve_izquierda()
        self.Tablero=self.Tablero.T
        self.actualiza_puntuacion()
        self.actualiza_ganador()

    def mueve_abajo(self):
        self.Tablero=self.Tablero.T
        self.mueve_derecha()
        self.Tablero=self.Tablero.T
        self.actualiza_puntuacion()
        self.actualiza_ganador()

    
    def actualizar_izquierda(self):
        self.mueve_izquierda()
        for i in range(self.size):
            for j in range(self.size):
                if self.Tablero[i][j]!=0:
                    self.cells[i][j].config(text=str(int(self.Tablero[i][j])))
                else:
                    self.cells[i][j].config(text="")
        
    def actualizar_derecha(self):
        self.mueve_derecha()
        for i in range(self.size):
            for j in range(self.size):
                if self.Tablero[i][j]!=0:
                    self.cells[i][j].config(text=str(int(self.Tablero[i][j])))
                else:
                    self.cells[i][j].config(text="")
        
    def actualizar_arriba(self):
        self.mueve_arriba()
        for i in range(self.size):
            for j in range(self.size):
                if self.Tablero[i][j]!=0:
                    self.cells[i][j].config(text=str(int(self.Tablero[i][j])),font=("Courier",14,"bold"))
                else:
                    self.cells[i][j].config(text="")
        
    def actualizar_abajo(self):
        self.mueve_abajo()
        for i in range(self.size):
            for j in range(self.size):
                if self.Tablero[i][j]!=0:
                    self.cells[i][j].config(text=str(int(self.Tablero[i][j])))
                else:
                    self.cells[i][j].config(text="")

    
ventana = tk.Tk()
app = App2048(ventana)
ventana.mainloop()


# _*_ coding: utf-8 _*_

def escribir_archivo(nombre_archivo,contenido_archivo):
    with open(nombre_archivo,"w") as archivo:
        archivo.write(contenido_archivo)

def obterner_entrada_usuario():
    print("\nIntroduce texto (escribe GUARDAR para salir)")
    lineas=[]
    while True:
        linea=input()
        if linea=="GUARDAR":
            break
        lineas.append(linea)
    return "\n".join(lineas)
def main():
    nombre_archivo=input("Introduce el nombre del archivo a crear:").strip()
    try:
        nuevo_contenido=obterner_entrada_usuario()
        escribir_archivo(nombre_archivo,nuevo_contenido)
        print(f"\nArchivo {nombre_archivo} creado correctamente")
    except OSError:
        print(f"No se puede crear el archivo {nombre_archivo}")

if __name__=="__main__":
    main()
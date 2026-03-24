import tkinter as tk

def guardar_notas():
    nota  = caja_texto.get()
    file = open('notas.txt', 'a')
    file.write(nota + '\n')
    file.close()
    caja_texto.delete(0, tk.END)

def ver_notas():
    file = open('notas.txt', 'r')
    nota = file.read()
    ver_notas_list.delete(0, tk.END)
    for i in nota.splitlines():
        ver_notas_list.insert(tk.END, i)
        
    file.close()
    


ventana = tk.Tk()
ventana.title("Gestor de Notas")
ventana.geometry("300x300")

etiqueta = tk.Label(ventana, text = "Guardar Notas")
etiqueta.pack()

caja_texto = tk.Entry(ventana, width = 10)
caja_texto.pack()

boton = tk.Button(ventana, text="Guardar", command=guardar_notas)
boton.pack()

botonDos = tk.Button(ventana, text= "Ver Notas", command=ver_notas)
botonDos.pack()

ver_notas_list = tk.Listbox(ventana, width=50)
ver_notas_list.pack()





ventana.mainloop()

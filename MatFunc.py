from tkinter import Button, Tk, Label, Entry, Frame
import matplotlib.pyplot as plt
import numpy as np
import math
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

fig, ax = plt.subplots(figsize=(5,4))
canvas = None

def ejemplo_reales():
    a.delete(0, "end")
    b.delete(0, "end")
    c.delete(0, "end")
    a.insert(0, "1")
    b.insert(0, "4")
    c.insert(0, "0")

def ejemplo_complejas():
    a.delete(0, "end")
    b.delete(0, "end")
    c.delete(0, "end")
    a.insert(0, "1")
    b.insert(0, "2")
    c.insert(0, "5")

def limpiar():
    a.delete(0, "end")
    b.delete(0, "end")
    c.delete(0, "end")

def graficar():
    try:
        global ax, canvas
        var_a = float(a.get())
        var_b = float(b.get())
        var_c = float(c.get())
        
        if var_a == 0:
            print("No se puede graficar: a=0 no es una ecuacion cuadratica")
            return
        
        # Limpiar la gráfica anterior
        ax.clear()
        
        # Crear rango de valores x
        x = np.linspace(-10, 10, 400)
        y = var_a * x**2 + var_b * x + var_c
        
        # Crear figura de matplotlib
        # fig, ax = plt.subplots(figsize=(5,4))
        ax.plot(x, y, 'b-', linewidth=2, label=f'{var_a}x² + {var_b}x + {var_c}')
        ax.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax.axvline(x=0, color='k', linestyle='-', linewidth=0.5)
        ax.grid(True, alpha=0.3)
        
        # Calcular y marcar las raíces si existen
        discriminante = var_b**2 - 4*var_a*var_c
        if discriminante >= 0:
            raiz = math.sqrt(discriminante)
            r_x1 = (-var_b + raiz) / (2*var_a)
            r_x2 = (-var_b - raiz) / (2*var_a)
            ax.plot([r_x1, r_x2], [0, 0], 'ro', markersize=8, label='Raíces')
        
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.set_title('Gráfica de la ecuación cuadrática')
        ax.legend()
        
        # Mostrar dentro de la ventana Tkinter
        if canvas is None:
            canvas = FigureCanvasTkAgg(fig, master=frame_grafica)  
            canvas.get_tk_widget().pack(fill="both", expand=True)
        canvas.draw()
        
    except:
        print("Por favor ingrese valores numericos en a, b y c.")

def resolver_ecuacion():
    try:
        var_a = float(a.get())
        var_b = float(b.get())
        var_c = float(c.get())
        if var_a == 0:
            x1.config(text ="x1 = Indefinido (a=0)")
            x2.config(text ="x2 = Indefinido (a=0)")
            return

        discriminante = var_b**2 - 4*var_a*var_c
        if discriminante < 0:
            x1.config(text ="x1 = No hay raíces reales")
            x2.config(text ="x2 = No hay raíces reales")
            return

        raiz = math.sqrt(discriminante)
        r_x1 = (-var_b + raiz) / (2*var_a)
        r_x2 = (-var_b - raiz) / (2*var_a)
        x1.config(text =f"x1 = {r_x1:.3f}")
        x2.config(text =f"x2 = {r_x2:.3f}")
    except:
        print("Por favor ingrese valores numericos en a, b y c.")
        
def zoom_in():
    global canvas
    ax.set_xlim(ax.get_xlim()[0]*0.8, ax.get_xlim()[1]*0.8)
    ax.set_ylim(ax.get_ylim()[0]*0.8, ax.get_ylim()[1]*0.8)
    canvas.draw()

def zoom_out():
    global canvas
    ax.set_xlim(ax.get_xlim()[0]*1.25, ax.get_xlim()[1]*1.25)
    ax.set_ylim(ax.get_ylim()[0]*1.25, ax.get_ylim()[1]*1.25)
    canvas.draw()



ventana = Tk()
ventana.geometry("900x900")
ventana.title("Mi primera ventana")
ventana.attributes("-type", "dialog")  # Hace que la ventana sea flotante en gestores de mosaico

titulo = Label(ventana, text="Sistema para encontrar las raices de una ecuacion cuadratica", font=("Arial", 16))
titulo.place(x=0, y=0)

constantes = Label(ventana, text ="a = \n\n b = \n\n c = ", font=("Arial", 10))
constantes.place(x=10, y=30)

ecuacion = Label(ventana, text ="ax^2 + bx + c = 0", font=("Arial", 16))
ecuacion.place(x=0, y=180)

a = Entry(ventana, width=10)
a.place(x=35, y=30)
b = Entry(ventana, width=10)
b.place(x=35, y=60)
c = Entry(ventana, width=10)
c.place(x=35, y=90)

x1 = Label(ventana, text ="x1 =", font=("Arial", 10))
x1.place(x=0, y=135)
x2 = Label(ventana, text ="x2 =", font=("Arial", 10))
x2.place(x=0, y=155)

btn1 = Button(ventana, text="Calcular", command=resolver_ecuacion)
btn1.place(x=15, y=220)
btn2 = Button(ventana, text="Ejemplo Raices Complejas", command=ejemplo_complejas)
btn2.place(x=75, y=220)
btn3 = Button(ventana, text="Ejemplo Raices Reales", command=ejemplo_reales)
btn3.place(x=230, y=220)
btn4 = Button(ventana, text="Graficar", command=graficar)
btn4.place(x=15, y=260)
btn5 = Button(ventana, text="Limpiar", command=limpiar)
btn5.place(x=75, y=260)
btn6 = Button(ventana, text="Zoom In (+)", command=zoom_in)
btn6.place(x=380, y=430)
btn7 = Button(ventana, text="Zoom Out (-)", command=zoom_out)
btn7.place(x=460, y=430)


# Frame donde se incrusta la gráfica
frame_grafica = Frame(ventana, width=500, height=400, bg="white")
frame_grafica.place(x=380, y=30)

ventana.mainloop()

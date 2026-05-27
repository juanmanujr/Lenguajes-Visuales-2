import tkinter as tk

def calcular_edad():
    try:
        año_nacimiento = int(entry_año.get())
        edad = 2025 - año_nacimiento
        label_resultado.config(text=f"Tu edad es: {edad} años")
    except ValueError:
        label_resultado.config(text="Por favor, ingresa un año válido.")

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Calculadora de Edad")

# Widgets
label_instruccion = tk.Label(ventana, text="Año de nacimiento:")
entry_año = tk.Entry(ventana)
boton_calcular = tk.Button(ventana, text="Calcular Edad", command=calcular_edad)
label_resultado = tk.Label(ventana, text="")

# Organizar con grid
label_instruccion.grid(row=0, column=0, padx=10, pady=10)
entry_año.grid(row=0, column=1, padx=10, pady=10)
boton_calcular.grid(row=1, column=0, columnspan=2, pady=10)
label_resultado.grid(row=2, column=0, columnspan=2)

# Iniciar la aplicación
ventana.mainloop()

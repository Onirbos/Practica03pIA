import tkinter as tk
from tkinter import ttk, messagebox

def actualizar_entry(entry, valor):
    """Limpia y coloca el valor en el Entry con 2 decimales"""
    entry.delete(0, tk.END)
    entry.insert(0, f"{valor:.2f}")

def calcular_temps():
    try:
        celsius = tbCelsius.get().strip()
        fahrenheit = tbFahrenheit.get().strip()
        kelvin = tbKelvin.get().strip()

        # Contar cuantos campos tienen valores
        campos_llenos = sum(bool(x) for x in [celsius, fahrenheit, kelvin])

        if campos_llenos == 0:
            messagebox.showwarning("Advertencia", "Ingrese un valor en Celsius, Fahrenheit o Kelvin.")
            return
        elif campos_llenos > 1:
            messagebox.showwarning("Advertencia", "Ingrese solo en un campo a la vez.")
            return

        if celsius:
            ce = float(celsius)
            fa = (ce * 9/5) + 32
            ke = ce + 273.15
            actualizar_entry(tbFahrenheit, fa)
            actualizar_entry(tbKelvin, ke)

        elif fahrenheit:
            fa = float(fahrenheit)
            ce = (fa - 32) * 5/9
            ke = ce + 273.15
            actualizar_entry(tbCelsius, ce)
            actualizar_entry(tbKelvin, ke)

        elif kelvin:
            ke = float(kelvin)
            ce = ke - 273.15
            fa = (ce * 9/5) + 32
            actualizar_entry(tbCelsius, ce)
            actualizar_entry(tbFahrenheit, fa)

    except ValueError:
        messagebox.showerror("Error", "Por favor ingrese un numero valido.")

def limpiar():
    tbCelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)

# ---------------- INTERFAZ -----------------
ventana = tk.Tk()
ventana.title("Conversor de Temperaturas")
ventana.geometry("350x250")
ventana.resizable(False, False)
ventana.configure(bg="#2c3e50")  # Fondo oscuro elegante

# Estilo ttk
style = ttk.Style()
style.configure("TLabel", font=("Segoe UI", 11, "bold"), foreground="white", background="#2c3e50")
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
style.map("TButton",
          foreground=[("active", "white")],
          background=[("active", "#1abc9c")])

# Frame principal
frame = ttk.Frame(ventana, padding=15)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Etiquetas y entradas
ttk.Label(frame, text="Celsius (C):").grid(row=0, column=0, padx=10, pady=10, sticky="e")
ttk.Label(frame, text="Fahrenheit (F):").grid(row=1, column=0, padx=10, pady=10, sticky="e")
ttk.Label(frame, text="Kelvin (K):").grid(row=2, column=0, padx=10, pady=10, sticky="e")

tbCelsius = ttk.Entry(frame, width=15, font=("Segoe UI", 10))
tbFahrenheit = ttk.Entry(frame, width=15, font=("Segoe UI", 10))
tbKelvin = ttk.Entry(frame, width=15, font=("Segoe UI", 10))
tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFahrenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Botones
btnCalcular = ttk.Button(frame, text="Calcular", command=calcular_temps)
btnLimpiar = ttk.Button(frame, text="Limpiar", command=limpiar)
btnSalir = ttk.Button(frame, text="Salir", command=ventana.quit)

btnCalcular.grid(row=3, column=0, columnspan=2, pady=10, sticky="ew")
btnLimpiar.grid(row=4, column=0, padx=5, pady=10, sticky="ew")
btnSalir.grid(row=4, column=1, padx=5, pady=10, sticky="ew")

# Ejecutar ventana
ventana.mainloop()


import tkinter as tk
from tkinter import messagebox
from Validaciones import Registro, Validaciones
from RegistroBD import RegistrosBD # Importar la nueva clase

class FormularioApp(tk.Tk):

    def __init__(self, baseDatos: RegistrosBD, salida_archivo='43LIDTS2025.txt'):
        super().__init__() # Llama al constructor de tk.Tk()
        self.title("Formulario de Registro en Python (POO)")
        self.geometry("350x450")
        self.baseDatos = baseDatos # Ahora usamos RegistrosBD
        self.salida_archivo = salida_archivo
        self.validaciones = Validaciones() # Instancia de Validaciones

        self.nombres = tk.StringVar()
        self.apellidos = tk.StringVar()
        self.edad = tk.StringVar()
        self.estatura = tk.StringVar()
        self.telefono = tk.StringVar()
        self.genero = tk.IntVar(value=0) 

        self.construirVentana()

   
    def construirVentana(self):
        pad = {'padx': 8, 'pady': 4}

        tk.Label(self, text="Nombres:").pack(**pad)
        tk.Entry(self, textvariable=self.nombres).pack(**pad)

        tk.Label(self, text="Apellido:").pack(**pad)
        tk.Entry(self, textvariable=self.apellidos).pack(**pad)

        tk.Label(self, text="Edad:").pack(**pad)
        tk.Entry(self, textvariable=self.edad).pack(**pad)

        tk.Label(self, text="Estatura (cm):").pack(**pad)
        tk.Entry(self, textvariable=self.estatura).pack(**pad)

        tk.Label(self, text="Telefono (10 dígitos):").pack(**pad)
        tk.Entry(self, textvariable=self.telefono).pack(**pad)

        tk.Label(self, text="Genero:").pack(**pad)
        tk.Radiobutton(self, text="Hombre", variable=self.genero,value=1).pack(**pad)
        tk.Radiobutton(self, text="Mujer", variable=self.genero, value=2).pack(**pad)

        tk.Button(self, text="Guardar", command=self.guardar).pack(**pad)
        tk.Button(self, text="Borrar Campos",command=self.limpiar_campos).pack(**pad)

    def limpiar_campos(self):
        self.nombres.set("")
        self.apellidos.set("")
        self.edad.set("")
        self.estatura.set("")
        self.telefono.set("")
        self.genero.set(0)

    def leer_campos(self):
        nombres = self.nombres.get().strip()
        apellidos = self.apellidos.get().strip()
        edad = self.edad.get().strip()
        estatura = self.estatura.get().strip()
        telefono = self.telefono.get().strip()
        genero = "Hombre" if self.genero.get() == 1 else "Mujer" if self.genero.get() == 2 else ""
        return nombres, apellidos, edad, estatura, telefono, genero
    
    def validar(self, nombres, apellidos, edad, estatura, telefono, genero) -> \
        bool:
        
        if not self.validaciones.texto_valido(nombres):
            messagebox.showerror("Error", "Nombre invalido (solo letras y espacios).")
            return False
        
        if not self.validaciones.texto_valido(apellidos):
            messagebox.showerror("Error", "Apellido invalidos (solo letras y espacios).")
            return False

        if not self.validaciones.entero_valido(edad):
            messagebox.showerror("Error Edad", "Valor de edad equivocado.")
            return False
            
        if not self.validaciones.decimal_valido(estatura):
            messagebox.showerror("Error", "Estatura invalida (usa numeros).")
            return False

        if not self.validaciones.telefono_valido(telefono):
            messagebox.showerror("Error", "Telefono invalido (10 dígitos numéricos).")
            return False

        if not genero:
            messagebox.showerror("Error", "Selecciona un genero.")
            return False
        
        return True

    def escribir_archivoTXT(self, datos: str):
        with open(self.salida_archivo, "a", encoding="utf-8") as f:
            f.write(datos + "\n")

    def guardar(self):
        nombres, apellidos, edad, estatura, telefono, genero = self.leer_campos()

        if not self.validar(nombres, apellidos, edad, estatura, telefono,genero):
            return

        valores_insertar = Registro(
            nombres=nombres,
            apellidos=apellidos,
            edad=int(edad),
            estatura=float(estatura),
            telefono=telefono,
            genero=genero
        )

        datos_texto = (
            f"Nombres: {valores_insertar.nombres}\n"
            f"Apellidos: {valores_insertar.apellidos}\n"
            f"Edad: {valores_insertar.edad} años\n"
            f"Estatura: {valores_insertar.estatura} cm\n"
            f"Telefono: {valores_insertar.telefono}\n"
            f"Genero: {valores_insertar.genero}"
        )

        # Guardar archivo
        try:
            self.escribir_archivoTXT(datos_texto)
        except Exception as ex:
            messagebox.showerror("Error Archivo", f"No fue posible escribir el archivo: \n{ex}")
            return

        # Guardar BD usando el nuevo método
        try:
            self.baseDatos.insertar(valores_insertar) # Insertar de 
            # RegistrosBD
        except Exception as err: # Cambiado para capturar excepciones válidas
            messagebox.showerror("Error BD", f"Error al insertar los datos:\n {err}")
            return
            
        messagebox.showinfo("Información", "Datos guardados con éxito.")
        self.limpiar_campos()

if __name__ == "__main__":

  
    infoBaseDatos = RegistrosBD(
        host="localhost",
        port=3306,
        user="root",
        password="1234", 
        database="POO"
    )

    app = FormularioApp(infoBaseDatos)
    app.mainloop()


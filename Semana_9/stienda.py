import tkinter as Ventana
from conexion import insertar_cliente, obtener_clientes, eliminar_cliente, actualizar_cliente

class SistemaTienda:
    def __init__(self):
        self.formulario = Ventana.Tk()
        self.formulario.geometry("600x600")
        self.formulario.title("Sistema de Tienda")

        self.label_mensaje = None
        self.label_resultado = None

        self.entry_id = None
        self.entry_nombre = None
        self.entry_apellido = None
        self.entry_email = None
        self.entry_historial = None  # 🔥 NUEVO

    def ejecutar_formulario(self):

        Ventana.Label(self.formulario, text="🛒 Sistema de Clientes", font=("Arial", 14)).pack(pady=10)

        Ventana.Label(self.formulario, text="ID").pack()
        self.entry_id = Ventana.Entry(self.formulario)
        self.entry_id.pack()

        Ventana.Label(self.formulario, text="Nombre").pack()
        self.entry_nombre = Ventana.Entry(self.formulario)
        self.entry_nombre.pack()

        Ventana.Label(self.formulario, text="Apellido").pack()
        self.entry_apellido = Ventana.Entry(self.formulario)
        self.entry_apellido.pack()

        Ventana.Label(self.formulario, text="Email").pack()
        self.entry_email = Ventana.Entry(self.formulario)
        self.entry_email.pack()

        # 🔥 HISTORIAL
        Ventana.Label(self.formulario, text="Historial").pack()
        self.entry_historial = Ventana.Entry(self.formulario)
        self.entry_historial.pack()

        self.label_mensaje = Ventana.Label(self.formulario, text="")
        self.label_mensaje.pack(pady=5)

        self.label_resultado = Ventana.Label(self.formulario, text="")
        self.label_resultado.pack(pady=10)

        Ventana.Button(self.formulario, text="Guardar", command=self.guardar).pack(pady=5)
        Ventana.Button(self.formulario, text="Mostrar", command=self.mostrar).pack(pady=5)
        Ventana.Button(self.formulario, text="Actualizar", command=self.actualizar).pack(pady=5)
        Ventana.Button(self.formulario, text="Eliminar", command=self.eliminar).pack(pady=5)
        Ventana.Button(self.formulario, text="Limpiar", command=self.limpiar).pack(pady=5)

        return self.formulario

    def guardar(self):
        nombre = self.entry_nombre.get()
        apellido = self.entry_apellido.get()
        email = self.entry_email.get()
        historial = self.entry_historial.get()

        if nombre == "" or apellido == "" or email == "" or historial == "":
            self.label_mensaje.config(text="⚠️ Campos vacíos")
            return

        insertar_cliente(nombre, apellido, email, historial)
        self.label_mensaje.config(text="✔️ Guardado")

    def mostrar(self):
        datos = obtener_clientes()

        if not datos:
            self.label_resultado.config(text="No hay datos")
            return

        texto = "\n".join([str(d) for d in datos])
        self.label_resultado.config(text=texto)

    def eliminar(self):
        id = self.entry_id.get()

        if id == "":
            self.label_mensaje.config(text="⚠️ Ingrese ID")
            return

        eliminar_cliente(id)
        self.label_mensaje.config(text="🗑️ Cliente eliminado")

    def actualizar(self):
        id = self.entry_id.get()
        nombre = self.entry_nombre.get()
        apellido = self.entry_apellido.get()
        email = self.entry_email.get()
        historial = self.entry_historial.get()

        if id == "" or nombre == "" or apellido == "" or email == "" or historial == "":
            self.label_mensaje.config(text="⚠️ Campos vacíos")
            return

        actualizar_cliente(id, nombre, apellido, email, historial)
        self.label_mensaje.config(text="✏️ Cliente actualizado")

    def limpiar(self):
        self.entry_id.delete(0, Ventana.END)
        self.entry_nombre.delete(0, Ventana.END)
        self.entry_apellido.delete(0, Ventana.END)
        self.entry_email.delete(0, Ventana.END)
        self.entry_historial.delete(0, Ventana.END)

        self.label_mensaje.config(text="")
        self.label_resultado.config(text="")
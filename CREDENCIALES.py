

# LIBRERÍA

import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog

import hashlib
from cryptography.fernet import Fernet

import os


# OBTENER RUTA DEL ESCRITORIO


desktop = os.path.join(
    os.path.expanduser("~"),
    "Desktop"
)


# PILA (HISTORIAL)


class Pila:

    def __init__(self):

        self.items = []

    def push(self, dato):

        self.items.append(dato)

    def pop(self):

        if not self.esta_vacia():

            return self.items.pop()

    def esta_vacia(self):

        return len(self.items) == 0

    def obtener_elementos(self):

        return reversed(self.items)


# COLA (SOLICITUDES)


class Cola:

    def __init__(self):

        self.items = []

    def enqueue(self, dato):

        self.items.append(dato)

    def dequeue(self):

        if not self.esta_vacia():

            return self.items.pop(0)

    def esta_vacia(self):

        return len(self.items) == 0

    def obtener_elementos(self):

        return self.items


# NODO


class Nodo:

    def __init__(self, plataforma, correo, password):

        self.plataforma = plataforma
        self.correo = correo
        self.password = password
        self.siguiente = None


# LISTA ENLAZADA


class ListaEnlazada:

    def __init__(self):

        self.cabeza = None

    
    # INSERTAR
    

    def insertar(self, plataforma, correo, password):

        nuevo = Nodo(
            plataforma,
            correo,
            password
        )

        nuevo.siguiente = self.cabeza

        self.cabeza = nuevo

    
    # BUSCAR
    

    def buscar(self, plataforma):

        actual = self.cabeza

        while actual:

            if actual.plataforma == plataforma:

                return actual

            actual = actual.siguiente

        return None

    
    # ELIMINAR
    

    def eliminar(self, plataforma):

        actual = self.cabeza
        anterior = None

        while actual:

            if actual.plataforma == plataforma:

                if anterior:

                    anterior.siguiente = actual.siguiente

                else:

                    self.cabeza = actual.siguiente

                return True

            anterior = actual
            actual = actual.siguiente

        return False


# ESTRUCTURAS PRINCIPALES


usuarios = {}

credenciales = {}

historial = Pila()

solicitudes = Cola()

usuario_actual = None


# CIFRADO


clave_secreta = Fernet.generate_key()

cipher = Fernet(clave_secreta)


# HASH


def generar_hash(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# VENTANA PRINCIPAL


root = tk.Tk()

root.title(
    "Sistema Seguro de Credenciales"
)

root.geometry("1000x650")

root.config(bg="#121212")


# CONTENEDOR PRINCIPAL


contenedor = tk.Frame(
    root,
    bg="#121212"
)

contenedor.pack(
    fill="both",
    expand=True
)


# LIMPIAR CONTENIDO


def limpiar_contenido():

    for widget in frame_dinamico.winfo_children():

        widget.destroy()


# REGISTRAR USUARIO


def registrar_usuario():

    usuario = entry_usuario_registro.get()

    password = entry_password_registro.get()

    if usuario == "" or password == "":

        messagebox.showerror(
            "Error",
            "Complete todos los campos."
        )

        return

    if usuario in usuarios:

        messagebox.showerror(
            "Error",
            "El usuario ya existe."
        )

        return

    usuarios[usuario] = generar_hash(password)

    historial.push(
        f"Usuario registrado: {usuario}"
    )

    messagebox.showinfo(
        "Éxito",
        "Usuario registrado correctamente."
    )

    entry_usuario_registro.delete(0, tk.END)

    entry_password_registro.delete(0, tk.END)


# LOGIN


def iniciar_sesion():

    global usuario_actual

    usuario = entry_usuario_login.get()

    password = entry_password_login.get()

    solicitudes.enqueue(usuario)

    if usuario in usuarios:

        if usuarios[usuario] == generar_hash(password):

            usuario_actual = usuario

            historial.push(
                f"Inicio de sesión: {usuario}"
            )

            frame_login.pack_forget()

            frame_panel.pack(
                fill="both",
                expand=True
            )

            label_bienvenida.config(
                text=f"Bienvenido {usuario}"
            )

        else:

            messagebox.showerror(
                "Error",
                "Contraseña incorrecta."
            )

    else:

        messagebox.showerror(
            "Error",
            "Usuario no encontrado."
        )


# GUARDAR TXT EN EL ESCRITORIO


def guardar_txt():

    if usuario_actual not in credenciales:

        messagebox.showerror(
            "Error",
            "No hay credenciales."
        )

        return

    ruta = os.path.join(
        desktop,
        f"{usuario_actual}_credenciales.txt"
    )

    archivo = open(
        ruta,
        "w",
        encoding="utf-8"
    )

    lista = credenciales[usuario_actual]

    actual = lista.cabeza

    while actual:

        password = cipher.decrypt(
            actual.password
        ).decode()

        archivo.write(
            f"{actual.plataforma}|"
            f"{actual.correo}|"
            f"{password}\n"
        )

        actual = actual.siguiente

    archivo.close()

    historial.push(
        f"{usuario_actual} exportó TXT"
    )

    messagebox.showinfo(
        "Éxito",
        f"Archivo guardado en:\n{ruta}"
    )


# IMPORTAR TXT


def importar_txt():

    archivo_txt = filedialog.askopenfilename(
        title="Seleccionar TXT",
        filetypes=[("Archivos TXT", "*.txt")]
    )

    if not archivo_txt:

        return

    if usuario_actual not in credenciales:

        credenciales[usuario_actual] = ListaEnlazada()

    lista = credenciales[usuario_actual]

    archivo = open(
        archivo_txt,
        "r",
        encoding="utf-8"
    )

    lineas = archivo.readlines()

    archivo.close()

    for linea in lineas:

        datos = linea.strip().split("|")

        if len(datos) == 3:

            plataforma = datos[0]
            correo = datos[1]
            password = datos[2]

            password_cifrada = cipher.encrypt(
                password.encode()
            )

            existente = lista.buscar(plataforma)

            if existente:

                existente.correo = correo
                existente.password = password_cifrada

            else:

                lista.insertar(
                    plataforma,
                    correo,
                    password_cifrada
                )

    historial.push(
        f"{usuario_actual} importó TXT"
    )

    messagebox.showinfo(
        "Éxito",
        "Credenciales importadas."
    )


# MOSTRAR GUARDAR


def mostrar_guardar():

    limpiar_contenido()

    titulo = tk.Label(
        frame_dinamico,
        text="Guardar Credencial",
        font=("Arial", 20, "bold"),
        bg="#1e1e1e",
        fg="white"
    )

    titulo.pack(pady=20)

    tk.Label(
        frame_dinamico,
        text="Plataforma",
        bg="#1e1e1e",
        fg="white"
    ).pack()

    entry_plataforma = tk.Entry(
        frame_dinamico,
        width=40
    )

    entry_plataforma.pack(pady=5)

    tk.Label(
        frame_dinamico,
        text="Correo",
        bg="#1e1e1e",
        fg="white"
    ).pack()

    entry_correo = tk.Entry(
        frame_dinamico,
        width=40
    )

    entry_correo.pack(pady=5)

    tk.Label(
        frame_dinamico,
        text="Contraseña",
        bg="#1e1e1e",
        fg="white"
    ).pack()

    entry_password = tk.Entry(
        frame_dinamico,
        width=40,
        show="*"
    )

    entry_password.pack(pady=5)

    
    # GUARDAR CREDENCIAL
    

    def guardar():

        plataforma = entry_plataforma.get()

        correo = entry_correo.get()

        password = entry_password.get()

        if not plataforma or not correo or not password:

            messagebox.showerror(
                "Error",
                "Complete todos los campos."
            )

            return

        password_cifrada = cipher.encrypt(
            password.encode()
        )

        if usuario_actual not in credenciales:

            credenciales[usuario_actual] = ListaEnlazada()

        lista = credenciales[usuario_actual]

        existente = lista.buscar(plataforma)

        if existente:

            existente.correo = correo
            existente.password = password_cifrada

        else:

            lista.insertar(
                plataforma,
                correo,
                password_cifrada
            )

        historial.push(
            f"{usuario_actual} guardó {plataforma}"
        )

        messagebox.showinfo(
            "Éxito",
            "Credencial guardada."
        )

    
    # BOTÓN GUARDAR
    

    btn_guardar = tk.Button(
        frame_dinamico,
        text="Guardar",
        command=guardar,
        bg="#4CAF50",
        fg="white",
        width=20,
        height=2
    )

    btn_guardar.pack(pady=10)

    
    # BOTÓN EXPORTAR TXT
    

    btn_exportar = tk.Button(
        frame_dinamico,
        text="Guardar TXT",
        command=guardar_txt,
        bg="#9C27B0",
        fg="white",
        width=20,
        height=2
    )

    btn_exportar.pack(pady=10)

    
    # BOTÓN IMPORTAR TXT
    

    btn_importar = tk.Button(
        frame_dinamico,
        text="Importar TXT",
        command=importar_txt,
        bg="#607D8B",
        fg="white",
        width=20,
        height=2
    )

    btn_importar.pack(pady=10)


# MOSTRAR CONSULTAR


def mostrar_consultar():

    limpiar_contenido()

    titulo = tk.Label(
        frame_dinamico,
        text="Consultar Credencial",
        font=("Arial", 20, "bold"),
        bg="#1e1e1e",
        fg="white"
    )

    titulo.pack(pady=20)

    tk.Label(
        frame_dinamico,
        text="Plataforma",
        bg="#1e1e1e",
        fg="white"
    ).pack()

    entry_plataforma = tk.Entry(
        frame_dinamico,
        width=40
    )

    entry_plataforma.pack(pady=10)

    resultado = tk.Text(
        frame_dinamico,
        width=60,
        height=10
    )

    resultado.pack(pady=20)

    def consultar():

        plataforma = entry_plataforma.get()

        resultado.delete("1.0", tk.END)

        if usuario_actual in credenciales:

            lista = credenciales[usuario_actual]

            nodo = lista.buscar(plataforma)

            if nodo:

                correo = nodo.correo

                password = cipher.decrypt(
                    nodo.password
                ).decode()

                historial.push(
                    f"{usuario_actual} consultó {plataforma}"
                )

                resultado.insert(
                    tk.END,
                    f"Plataforma: {plataforma}\n\n"
                    f"Correo: {correo}\n\n"
                    f"Contraseña: {password}"
                )

            else:

                resultado.insert(
                    tk.END,
                    "La plataforma no existe."
                )

    btn_consultar = tk.Button(
        frame_dinamico,
        text="Consultar",
        command=consultar,
        bg="#2196F3",
        fg="white",
        width=20,
        height=2
    )

    btn_consultar.pack(pady=10)


# MOSTRAR ELIMINAR


def mostrar_eliminar():

    limpiar_contenido()

    titulo = tk.Label(
        frame_dinamico,
        text="Eliminar Credencial",
        font=("Arial", 20, "bold"),
        bg="#1e1e1e",
        fg="white"
    )

    titulo.pack(pady=20)

    tk.Label(
        frame_dinamico,
        text="Plataforma",
        bg="#1e1e1e",
        fg="white"
    ).pack()

    entry_plataforma = tk.Entry(
        frame_dinamico,
        width=40
    )

    entry_plataforma.pack(pady=10)

    def eliminar():

        plataforma = entry_plataforma.get()

        if usuario_actual in credenciales:

            lista = credenciales[usuario_actual]

            eliminado = lista.eliminar(
                plataforma
            )

            if eliminado:

                historial.push(
                    f"{usuario_actual} eliminó {plataforma}"
                )

                messagebox.showinfo(
                    "Éxito",
                    "Credencial eliminada."
                )

            else:

                messagebox.showerror(
                    "Error",
                    "La plataforma no existe."
                )

    btn_eliminar = tk.Button(
        frame_dinamico,
        text="Eliminar",
        command=eliminar,
        bg="#FF9800",
        fg="white",
        width=20,
        height=2
    )

    btn_eliminar.pack(pady=20)


# MOSTRAR HISTORIAL


def mostrar_historial():

    limpiar_contenido()

    titulo = tk.Label(
        frame_dinamico,
        text="Historial",
        font=("Arial", 20, "bold"),
        bg="#1e1e1e",
        fg="white"
    )

    titulo.pack(pady=20)

    texto = tk.Text(
        frame_dinamico,
        width=70,
        height=20
    )

    texto.pack(pady=20)

    for accion in historial.obtener_elementos():

        texto.insert(
            tk.END,
            accion + "\n"
        )


# MOSTRAR SOLICITUDES


def mostrar_solicitudes():

    limpiar_contenido()

    titulo = tk.Label(
        frame_dinamico,
        text="Solicitudes",
        font=("Arial", 20, "bold"),
        bg="#1e1e1e",
        fg="white"
    )

    titulo.pack(pady=20)

    texto = tk.Text(
        frame_dinamico,
        width=70,
        height=20
    )

    texto.pack(pady=20)

    for solicitud in solicitudes.obtener_elementos():

        texto.insert(
            tk.END,
            solicitud + "\n"
        )


# CERRAR SESIÓN


def cerrar_sesion():

    frame_panel.pack_forget()

    frame_login.pack(
        fill="both",
        expand=True
    )


# LOGIN FRAME


frame_login = tk.Frame(
    contenedor,
    bg="#121212"
)

frame_login.pack(
    fill="both",
    expand=True
)

titulo = tk.Label(
    frame_login,
    text="SISTEMA SEGURO DE CREDENCIALES",
    font=("Arial", 24, "bold"),
    bg="#121212",
    fg="white"
)

titulo.pack(pady=20)


# REGISTRO


frame_registro = tk.LabelFrame(
    frame_login,
    text="Registro",
    bg="#1e1e1e",
    fg="white",
    padx=20,
    pady=20
)

frame_registro.pack(pady=10)

tk.Label(
    frame_registro,
    text="Usuario",
    bg="#1e1e1e",
    fg="white"
).pack()

entry_usuario_registro = tk.Entry(
    frame_registro,
    width=30
)

entry_usuario_registro.pack(pady=5)

tk.Label(
    frame_registro,
    text="Contraseña",
    bg="#1e1e1e",
    fg="white"
).pack()

entry_password_registro = tk.Entry(
    frame_registro,
    width=30,
    show="*"
)

entry_password_registro.pack(pady=5)

btn_registrar = tk.Button(
    frame_registro,
    text="Registrar Usuario",
    command=registrar_usuario,
    bg="#2196F3",
    fg="white",
    width=20
)

btn_registrar.pack(pady=10)


# LOGIN


frame_inicio = tk.LabelFrame(
    frame_login,
    text="Inicio de Sesión",
    bg="#1e1e1e",
    fg="white",
    padx=20,
    pady=20
)

frame_inicio.pack(pady=20)

tk.Label(
    frame_inicio,
    text="Usuario",
    bg="#1e1e1e",
    fg="white"
).pack()

entry_usuario_login = tk.Entry(
    frame_inicio,
    width=30
)

entry_usuario_login.pack(pady=5)

tk.Label(
    frame_inicio,
    text="Contraseña",
    bg="#1e1e1e",
    fg="white"
).pack()

entry_password_login = tk.Entry(
    frame_inicio,
    width=30,
    show="*"
)

entry_password_login.pack(pady=5)

btn_login = tk.Button(
    frame_inicio,
    text="Iniciar Sesión",
    command=iniciar_sesion,
    bg="#4CAF50",
    fg="white",
    width=20
)

btn_login.pack(pady=10)


# PANEL PRINCIPAL


frame_panel = tk.Frame(
    contenedor,
    bg="#121212"
)


# MENÚ


menu = tk.Frame(
    frame_panel,
    bg="#1f1f1f",
    width=250
)

menu.pack(
    side="left",
    fill="y"
)

label_bienvenida = tk.Label(
    menu,
    text="Bienvenido",
    font=("Arial", 18, "bold"),
    bg="#1f1f1f",
    fg="white"
)

label_bienvenida.pack(pady=20)

estilo = {

    "width": 20,
    "height": 2,
    "font": ("Arial", 11, "bold"),
    "bd": 0
}

tk.Button(
    menu,
    text="Guardar",
    command=mostrar_guardar,
    bg="#4CAF50",
    fg="white",
    **estilo
).pack(pady=10)

tk.Button(
    menu,
    text="Consultar",
    command=mostrar_consultar,
    bg="#2196F3",
    fg="white",
    **estilo
).pack(pady=10)

tk.Button(
    menu,
    text="Eliminar",
    command=mostrar_eliminar,
    bg="#FF9800",
    fg="white",
    **estilo
).pack(pady=10)

tk.Button(
    menu,
    text="Historial",
    command=mostrar_historial,
    bg="#9C27B0",
    fg="white",
    **estilo
).pack(pady=10)

tk.Button(
    menu,
    text="Solicitudes",
    command=mostrar_solicitudes,
    bg="#607D8B",
    fg="white",
    **estilo
).pack(pady=10)

tk.Button(
    menu,
    text="Cerrar Sesión",
    command=cerrar_sesion,
    bg="#f44336",
    fg="white",
    **estilo
).pack(pady=30)


# ÁREA DINÁMICA


frame_dinamico = tk.Frame(
    frame_panel,
    bg="#1e1e1e"
)

frame_dinamico.pack(
    side="right",
    fill="both",
    expand=True
)


# EJECUTAR


root.mainloop()
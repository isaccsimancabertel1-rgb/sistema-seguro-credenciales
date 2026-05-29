# 🔐 Sistema Seguro de Gestión de Credenciales

## 📄 Descripción

Este proyecto consiste en el desarrollo de un sistema seguro de gestión de credenciales implementado en Python.

La aplicación permite registrar usuarios, almacenar credenciales cifradas y administrar información sensible utilizando técnicas de seguridad informática y estructuras de datos.

El sistema implementa:

* 🔒 Hash SHA-256 para protección de contraseñas
* 🔐 Cifrado simétrico con Fernet
* 📚 Pilas para historial de acciones
* 📥 Colas para solicitudes de acceso
* 🔗 Listas enlazadas para gestión de credenciales
* 📄 Exportación e importación mediante archivos TXT
* 💻 Funcionamiento completo en consola

---

## 🛠 Tecnologías Utilizadas

* [Python](https://www.python.org/)
* [hashlib](https://docs.python.org/3/library/hashlib.html)
* [cryptography](https://pypi.org/project/cryptography/)
* [os](https://docs.python.org/3/library/os.html)

---

## ⚙️ Funcionalidades del Sistema

### 👤 Registro de Usuarios

El sistema permite crear usuarios almacenando sus contraseñas mediante hash SHA-256.

```python
usuarios[usuario] = generar_hash(password)
```

---

### 🔑 Inicio de Sesión

Valida las credenciales ingresadas por el usuario de forma segura.

```python
if usuarios[usuario] == generar_hash(password):
```

---

### 🔐 Cifrado de Credenciales

Las contraseñas de plataformas son cifradas utilizando Fernet.

```python
password_cifrada = cipher.encrypt(password.encode())
```

---

### 📚 Historial con Pilas

Se registra cada acción realizada dentro del sistema utilizando una pila.

```python
historial.push(f"{usuario_actual} guardó {plataforma}")
```

---

### 📥 Solicitudes con Colas

Las solicitudes de inicio de sesión se almacenan mediante una cola.

```python
solicitudes.enqueue(usuario)
```

---

### 🔗 Gestión mediante Lista Enlazada

Las credenciales son organizadas usando listas enlazadas.

```python
lista.insertar(plataforma, correo, password_cifrada)
```

---

### 📄 Exportar Credenciales TXT

Permite exportar las credenciales al escritorio del usuario.

```python
archivo.write(
    f"{actual.plataforma}|"
    f"{actual.correo}|"
    f"{password}\n"
)
```

---

### 📂 Importar Credenciales TXT

El sistema puede importar credenciales desde archivos TXT.

```python
lineas = archivo.readlines()
```

---

## ▶️ Ejecución

### 📦 1. Instalar dependencias

```bash
pip install cryptography
```

---

### ▶️ 2. Ejecutar el programa

```bash
python main.py
```

---

## 📈 Resultados

El sistema desarrollado permite:

* 🔐 Almacenar credenciales de forma segura
* 👤 Registrar e iniciar sesión de usuarios
* 🔒 Cifrar y descifrar contraseñas
* 📚 Gestionar historial mediante pilas
* 📥 Procesar solicitudes con colas
* 🔗 Organizar información usando listas enlazadas
* 📄 Exportar e importar información mediante archivos TXT

Además, el proyecto demuestra la aplicación práctica de conceptos de seguridad informática y estructuras de datos en un entorno real.

---

## 📊 Presentación del Proyecto

El proyecto incluye una presentación explicando:

* Seguridad informática
* Criptografía
* Funciones hash
* Estructuras de datos
* Funcionamiento del sistema
* Implementación del código

---

## 👥 Autores

### *Isacc Simanca Bertel*

### *Laura Milena Sánchez Henao*


Aquí tienes la documentación completa y profesional para tu proyecto, estructurada para resaltar tanto la calidad del software como el proceso de co-creación con Inteligencia Artificial.

---

# 🚀 Nexus Inventory: Gestión de Activos de Próxima Generación

**Nexus Inventory** es una solución avanzada de gestión de inventarios local, desarrollada mediante una colaboración sinérgica entre la ingeniería humana y la **Inteligencia Artificial de última generación**. Este proyecto trasciende las interfaces tradicionales de escritorio para ofrecer una experiencia de usuario disruptiva, optimizada para la precisión operativa y la estética moderna.

## 🔗 Link de la Conversación

Puedes consultar el proceso de diseño, refactorización y toma de decisiones técnicas en el siguiente enlace:

https://gemini.google.com/share/3cb690274354

---

## 🛠️ Especificaciones Técnicas

El sistema ha sido construido bajo una **Arquitectura Modular (MVC)**, garantizando que la lógica de negocio, la gestión de datos y la interfaz de usuario operen de forma independiente para facilitar su escalabilidad.

| Componente | Tecnología | Propósito |
| --- | --- | --- |
| **Lenguaje** | Python 3.x | Núcleo de ejecución robusto y versátil. |
| **GUI** | Tkinter | Interfaz gráfica nativa con optimización DPI. |
| **Base de Datos** | SQLite3 | Motor de base de datos relacional ligero y eficiente. |
| **Persistencia** | `inventario.db` | Almacenamiento local seguro de todos los registros. |
| **Diseño** | Flat & Modern UI | Estética futurista con enfoque en usabilidad. |

---

## ✨ Características de la Interfaz

Nexus rompe con la estética gris de las aplicaciones tradicionales de Windows para ofrecer:

* **Modo Claro Futurista:** Una paleta de colores basada en grises pasteles, blanco puro y acentos en morado eléctrico (`#6C63FF`).
* **Sidebar de Navegación:** Una barra lateral oscura estilo *Dashboard* que organiza las secciones de Inventario y Alertas.
* **Diseño Táctil:** Botones y campos de entrada con esquinas redondeadas y efectos de *hover* que responden a la interacción del usuario.
* **DPI Awareness:** Implementación de nitidez absoluta mediante `ctypes` para evitar el desenfoque en pantallas de alta resolución.

---

## 🚀 Guía de Ejecución

Sigue estos pasos para poner en marcha el sistema en tu entorno local:

### 1. Requisitos Previos

Asegúrate de tener instalado **Python 3.x**. Puedes verificarlo abriendo una terminal y escribiendo:

```bash
python --version

```

### 2. Descarga del Proyecto

Clona este repositorio o descarga los archivos fuente (`main.py`, `logic.py`, `database.py`) en una sola carpeta.

### 3. Preparación del Entorno

No se requieren librerías externas (como `pandas` o `customtkinter`), ya que el proyecto utiliza las bibliotecas estándar de Python para máxima compatibilidad.

### 4. Lanzamiento de la Aplicación

Navega mediante la terminal hasta la carpeta del proyecto y ejecuta el comando de inicio:

```bash
python main.py

```

---

## 🤖 Ingeniería de Prompts (Prompt Engineering)

Este proyecto es un caso de estudio sobre la **importancia de la precisión en la comunicación técnica**. La arquitectura y el diseño final fueron generados a partir del siguiente prompt de ingeniería de requerimientos:

> *"Actúa como un ingeniero de software experto en diseño de interfaces modernas para python. Refactoriza el código de la aplicación de inventario en una estructura modular de tres archivos llamados database.py, logic.py y main.py... El diseño visual debe ser disruptivo, futurista y sexy en modo claro, alejándose de la estética tradicional de windows. Implementa una distribución de interfaz con una barra lateral de navegación (sidebar) a la izquierda para las opciones principales y un panel de contenido a la derecha con bordes muy redondeados. Utiliza una paleta de colores sobria basada en azul oscuro, morado y grises pasteles... Asegura que el código esté perfectamente comentado para un nivel junior."*

Este ejercicio demuestra cómo un requerimiento detallado permite que la IA actúe no solo como un codificador, sino como un arquitecto y diseñador de software senior.

---

## 📁 Estructura de Archivos

* `database.py`: Gestión de conexiones, creación de tablas y ejecución de queries SQL.
* `logic.py`: Validaciones de datos, normalización de nombres (Capitalize) y formato de moneda COP.
* `main.py`: Punto de entrada, construcción de la GUI y manejo de eventos.
* `inventario.db`: Archivo generado automáticamente para la persistencia de datos.

---

**Desarrollado con ❤️ y con Gemini AI.**
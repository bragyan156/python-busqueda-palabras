import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# Archivo donde se guardarán los datos de forma persistente
DATA_FILE = "diccionario_data.json"

# Datos iniciales si el archivo no existe
DATOS_INICIALES = {
    "middleware": {"palabra": "Middleware", "definicion": "Software que actúa como puente entre un sistema operativo o base de datos y aplicaciones, facilitando la comunicación y gestión de datos."},
    "microservicios": {"palabra": "Microservicios", "definicion": "Arquitectura que estructura una aplicación como una colección de servicios pequeños, acoplados de forma débil y desplegables de forma independiente."},
    "interoperabilidad": {"palabra": "Interoperabilidad", "definicion": "Capacidad de diferentes sistemas, dispositivos o aplicaciones para conectarse, comunicarse y trabajar juntos sin restricciones."},
    "orquestación": {"palabra": "Orquestación", "definicion": "Coordinación y gestión automatizada de sistemas informáticos, middleware, y servicios para ejecutar un flujo de trabajo complejo."},
    "ipaas": {"palabra": "iPaaS", "definicion": "Plataforma de Integración como Servicio. Conjunto de servicios en la nube para integrar aplicaciones y datos en entornos híbridos."},
    "soa": {"palabra": "SOA", "definicion": "Arquitectura Orientada a Servicios. Estilo de diseño de software donde los servicios se proporcionan a los componentes mediante protocolos de comunicación a través de una red."},
    "esb": {"palabra": "ESB", "definicion": "Bus de Servicios Empresariales. Modelo de arquitectura para la comunicación entre aplicaciones de software que interactúan en una arquitectura orientada a servicios (SOA)."},
    "json": {"palabra": "JSON", "definicion": "JavaScript Object Notation. Formato de texto ligero para el intercambio de datos, fácil de leer y escribir para humanos y máquinas."},
    "soap": {"palabra": "SOAP", "definicion": "Protocolo estándar que define cómo dos objetos en diferentes procesos pueden comunicarse por medio de intercambio de datos XML."},
    "kafka": {"palabra": "Kafka", "definicion": "Plataforma de transmisión de eventos distribuidos de código abierto utilizada para canalizaciones de datos y análisis de streaming de alto rendimiento."},
    "corba": {"palabra": "CORBA", "definicion": "Estándar para la interoperabilidad de componentes de software en sistemas distribuidos, sin importar el lenguaje de programación en el que estén escritos."},
    "rpc": {"palabra": "RPC", "definicion": "Llamada a Procedimiento Remoto. Protocolo que permite a un programa ejecutar código en otra máquina de forma transparente."},
    "api gateway": {"palabra": "API Gateway", "definicion": "Servidor que actúa como un único punto de entrada (API) para un grupo de microservicios, manejando el enrutamiento, la composición y la traducción de protocolos."},
    "contenedores": {"palabra": "Contenedores", "definicion": "Paquetes de software estandarizados que contienen todos los elementos necesarios para ejecutarse en cualquier entorno (código, runtime, herramientas del sistema)."},
    "kubernetes": {"palabra": "Kubernetes", "definicion": "Plataforma de código abierto para automatizar la implementación, el escalado y la gestión de aplicaciones en contenedores."},
    "enrutamiento": {"palabra": "Enrutamiento", "definicion": "Proceso de selección de un camino para el tráfico en una red o entre o a través de múltiples redes."},
    "asincrónico": {"palabra": "Asincrónico", "definicion": "Tipo de comunicación o procesamiento donde las tareas no ocurren al mismo tiempo; el sistema no espera una respuesta inmediata para continuar funcionando."},
    "integración empresarial": {"palabra": "Integración empresarial", "definicion": "Uso de tecnologías y metodologías para conectar aplicaciones, datos, nubes y dispositivos dentro del ecosistema de TI de una organización."}
}

class DiccionarioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Diccionario Inteligente de Middleware e Integración")
        self.root.geometry("800x550")
        self.root.configure(padx=20, pady=20)
        
        self.diccionario = self.cargar_datos()
        
        self.crear_interfaz()
        self.actualizar_lista()

    # --- Persistencia de Datos ---
    def cargar_datos(self):
        """Carga los datos desde el archivo JSON o crea uno con datos iniciales si no existe."""
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'w', encoding='utf-8') as file:
                json.dump(DATOS_INICIALES, file, indent=4, ensure_ascii=False)
            return DATOS_INICIALES.copy()
        
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as file:
                return json.load(file)
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar la base de datos: {e}")
            return {}

    def guardar_datos(self):
        """Guarda el diccionario actual en el archivo JSON."""
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(self.diccionario, file, indent=4, ensure_ascii=False)

    # --- Lógica de la Interfaz ---
    def crear_interfaz(self):
        # Título
        lbl_titulo = tk.Label(self.root, text="Diccionario Tecnológico", font=("Helvetica", 18, "bold"))
        lbl_titulo.pack(pady=(0, 15))

        # Contenedor principal dividido (Lista izquierda, Detalles derecha)
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Panel Izquierdo (Búsqueda y Lista) ---
        left_frame = tk.Frame(main_frame, width=250)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))

        # Buscador
        search_frame = tk.Frame(left_frame)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.var_busqueda = tk.StringVar()
        self.var_busqueda.trace("w", self.filtrar_lista) # Filtro dinámico al escribir
        
        entry_buscar = ttk.Entry(search_frame, textvariable=self.var_busqueda, font=("Helvetica", 11))
        entry_buscar.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        btn_buscar = ttk.Button(search_frame, text="🔍 Buscar", command=self.buscar_palabra)
        btn_buscar.pack(side=tk.LEFT, padx=(5, 0))

        # Lista de palabras
        self.listbox = tk.Listbox(left_frame, font=("Helvetica", 11))
        self.listbox.pack(fill=tk.BOTH, expand=True)
        self.listbox.bind('<<ListboxSelect>>', self.seleccionar_palabra)

        # --- Panel Derecho (Formulario y Detalles) ---
        right_frame = tk.Frame(main_frame)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Campos de texto
        tk.Label(right_frame, text="Término / Palabra:", font=("Helvetica", 11, "bold")).pack(anchor=tk.W)
        self.entry_palabra = ttk.Entry(right_frame, font=("Helvetica", 12))
        self.entry_palabra.pack(fill=tk.X, pady=(5, 15))

        tk.Label(right_frame, text="Definición / Significado:", font=("Helvetica", 11, "bold")).pack(anchor=tk.W)
        self.text_definicion = tk.Text(right_frame, height=8, font=("Helvetica", 11), wrap=tk.WORD)
        self.text_definicion.pack(fill=tk.X, pady=(5, 15))

        # Botones de Acción
        btn_frame = tk.Frame(right_frame)
        btn_frame.pack(fill=tk.X, pady=10)

        ttk.Button(btn_frame, text="➕ Agregar", command=self.agregar_palabra).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        ttk.Button(btn_frame, text="💾 Actualizar", command=self.actualizar_palabra).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        ttk.Button(btn_frame, text="🗑️ Eliminar", command=self.eliminar_palabra).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        ttk.Button(btn_frame, text="🧹 Limpiar", command=self.limpiar_campos).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)

        ttk.Button(right_frame, text="❌ Salir", command=self.root.quit).pack(side=tk.BOTTOM, anchor=tk.E, pady=10)

    # --- Funciones Funcionales ---
    def actualizar_lista(self, filtro=""):
        """Llena el listbox con las palabras disponibles. Aplica filtro si existe."""
        self.listbox.delete(0, tk.END)
        for clave, datos in sorted(self.diccionario.items()):
            if filtro.lower() in clave:
                self.listbox.insert(tk.END, datos["palabra"])

    def filtrar_lista(self, *args):
        """Se activa al escribir en el campo de búsqueda."""
        self.actualizar_lista(self.var_busqueda.get())

    def seleccionar_palabra(self, event):
        """Muestra los detalles de la palabra seleccionada en la lista."""
        seleccion = self.listbox.curselection()
        if seleccion:
            palabra_seleccionada = self.listbox.get(seleccion[0]).lower()
            if palabra_seleccionada in self.diccionario:
                self.limpiar_campos()
                datos = self.diccionario[palabra_seleccionada]
                self.entry_palabra.insert(0, datos["palabra"])
                self.text_definicion.insert(tk.END, datos["definicion"])

    def buscar_palabra(self):
        """Busca una palabra exacta escrita en el campo de búsqueda."""
        palabra = self.var_busqueda.get().strip().lower()
        if not palabra:
            messagebox.showwarning("Advertencia", "Por favor ingrese un término a buscar.")
            return

        if palabra in self.diccionario:
            self.limpiar_campos()
            datos = self.diccionario[palabra]
            self.entry_palabra.insert(0, datos["palabra"])
            self.text_definicion.insert(tk.END, datos["definicion"])
        else:
            messagebox.showinfo("No encontrado", "El término no se encuentra en el diccionario.")

    def agregar_palabra(self):
        palabra = self.entry_palabra.get().strip()
        definicion = self.text_definicion.get("1.0", tk.END).strip()
        clave = palabra.lower()

        if not palabra or not definicion:
            messagebox.showwarning("Advertencia", "Ambos campos (Palabra y Definición) son obligatorios.")
            return

        if clave in self.diccionario:
            messagebox.showerror("Error", "La palabra ya existe en el diccionario. Use 'Actualizar' para modificarla.")
            return

        self.diccionario[clave] = {"palabra": palabra, "definicion": definicion}
        self.guardar_datos()
        self.actualizar_lista()
        self.limpiar_campos()
        messagebox.showinfo("Éxito", f"'{palabra}' agregada correctamente.")

    def actualizar_palabra(self):
        palabra = self.entry_palabra.get().strip()
        definicion = self.text_definicion.get("1.0", tk.END).strip()
        clave = palabra.lower()

        if not palabra or not definicion:
            messagebox.showwarning("Advertencia", "Ambos campos son obligatorios para actualizar.")
            return

        if clave not in self.diccionario:
            messagebox.showerror("Error", "La palabra no existe. Use 'Agregar' para crearla.")
            return

        self.diccionario[clave]["definicion"] = definicion
        self.guardar_datos()
        self.limpiar_campos()
        messagebox.showinfo("Éxito", f"Definición de '{palabra}' actualizada.")

    def eliminar_palabra(self):
        palabra = self.entry_palabra.get().strip()
        clave = palabra.lower()

        if not palabra:
            messagebox.showwarning("Advertencia", "Seleccione o escriba la palabra a eliminar.")
            return

        if clave not in self.diccionario:
            messagebox.showerror("Error", "La palabra no se encuentra en el diccionario.")
            return

        confirmar = messagebox.askyesno("Confirmar", f"¿Está seguro de que desea eliminar '{palabra}'?")
        if confirmar:
            del self.diccionario[clave]
            self.guardar_datos()
            self.actualizar_lista()
            self.limpiar_campos()
            messagebox.showinfo("Éxito", "Término eliminado correctamente.")

    def limpiar_campos(self):
        """Limpia los cuadros de texto de la derecha."""
        self.entry_palabra.delete(0, tk.END)
        self.text_definicion.delete("1.0", tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = DiccionarioApp(root)
    root.mainloop()
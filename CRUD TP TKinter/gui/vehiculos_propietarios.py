import tkinter as tk
from tkinter import ttk


class VehiculosPropietarios:

    def __init__(self, parent, repositorio):
        self.parent = parent
        self.repositorio = repositorio

        self.crear_interfaz()
        self.cargar_datos()

    def crear_interfaz(self):

        contenedor = ttk.Frame(self.parent,padding=15)

        contenedor.pack(fill="both",expand=True)

        titulo = ttk.Label(contenedor,text="Vehículos y Propietarios",font=("Segoe UI", 18, "bold"))

        titulo.grid(row=0,column=0,columnspan=2,pady=(0, 15))

        barra_superior = ttk.Frame(contenedor)
        barra_superior.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 10))

        ttk.Label(barra_superior, text="Buscar:").pack(side="left", padx=(0, 5))

        self.busqueda_var = tk.StringVar()
        self.busqueda_var.trace_add("write", lambda *args: self._filtrar_datos())

        entry_busqueda = ttk.Entry(barra_superior, textvariable=self.busqueda_var, width=40)
        entry_busqueda.pack(side="left", fill="x", expand=True)

        ttk.Button(barra_superior,text="Limpiar búsqueda",command=lambda: self.busqueda_var.set("")).pack(side="left", padx=(5, 0))

        columnas = ["id","patente","marca","modelo","anio","dni","nombre","apellido","telefono"]

        self.tabla = ttk.Treeview(contenedor,columns=columnas,show="headings")

        nombres = {
            "id": "ID",
            "patente": "Patente",
            "marca": "Marca",
            "modelo": "Modelo",
            "anio": "Año",
            "dni": "DNI",
            "nombre": "Nombre",
            "apellido": "Apellido",
            "telefono": "Teléfono"
        }

        for columna in columnas:

            self.tabla.heading(columna,text=nombres[columna])

            self.tabla.column(columna,width=120,anchor="center")

        scrollbar_y = ttk.Scrollbar(contenedor,orient="vertical",command=self.tabla.yview)

        scrollbar_x = ttk.Scrollbar(contenedor,orient="horizontal",command=self.tabla.xview)

        self.tabla.configure(yscrollcommand=scrollbar_y.set,xscrollcommand=scrollbar_x.set)

        self.tabla.grid(row=2,column=0,sticky="nsew")

        scrollbar_y.grid(row=2,column=1,sticky="ns")

        scrollbar_x.grid(row=3,column=0,sticky="ew")

        contenedor.rowconfigure(2,weight=1)

        contenedor.columnconfigure(0,weight=1)

        boton_recargar = ttk.Button(barra_superior,text="Recargar",command=self.cargar_datos)

        boton_recargar.pack(side="left", padx=(10, 0))

    def cargar_datos(self):
        # Obtener los datos mediante JOIN y guardarlos en cache
        self.registros_todos = self.repositorio.listar_con_propietarios()
        self._filtrar_datos()

    def _filtrar_datos(self):

        # Limpia la tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        texto = self.busqueda_var.get().strip().lower()

        columnas = ["id","patente","marca","modelo","anio","dni","nombre","apellido","telefono"]

        # Carga los datos que coincidan con el texto de busqueda
        for registro in getattr(self, "registros_todos", []):
            valores = [registro[columna] for columna in columnas]

            if texto and not any(texto in str(valor).lower() for valor in valores):
                continue

            self.tabla.insert("", "end", values=valores)





        
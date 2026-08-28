import tkinter as tk
from tkinter import ttk, messagebox


class CRUDGui:

    def __init__(self, parent, titulo, campos, repositorio, id_field="id"):
        self.parent = parent
        self.titulo = titulo
        self.campos = campos
        self.repositorio = repositorio
        self.id_field = id_field

        # diccionario que almacena las referencias a cada entry
        self.entries = {}

        self.registro_seleccionado = None

        # guarda todos los registros trados del repositorio
        self.registros_todos = []

        self._crear_interfaz()
        self._cargar_registros()

    def _crear_interfaz(self):
        contenedor = ttk.Frame(self.parent, padding=15)
        contenedor.pack(fill="both", expand=True)

        ttk.Label(contenedor,text=self.titulo,font=("Segoe UI", 18, "bold")).pack(pady=(0, 15))

        formulario = ttk.LabelFrame(contenedor,text="Datos",padding=15)
        formulario.pack(fill="x")

        # genera label y entry dinamico:
   
        for fila, (nombre, etiqueta) in enumerate(self.campos):
            ttk.Label(formulario,text=f"{etiqueta}:").grid(row=fila, column=0, sticky="w", padx=5, pady=6)

            entry = ttk.Entry(formulario, width=45)
            entry.grid(row=fila, column=1, sticky="ew", padx=5, pady=6)
            
            self.entries[nombre] = entry

        formulario.columnconfigure(1, weight=1)

        botones = ttk.Frame(contenedor)
        botones.pack(fill="x", pady=12)

        ttk.Button(botones,text="Crear",command=self.crear).pack(side="left", padx=4)

        ttk.Button(botones,text="Actualizar",command=self.actualizar).pack(side="left", padx=4)

        ttk.Button(botones,text="Eliminar",command=self.eliminar).pack(side="left", padx=4)

        ttk.Button(botones,text="Limpiar",command=self.limpiar).pack(side="left", padx=4)

        busqueda = ttk.Frame(contenedor)
        busqueda.pack(fill="x", pady=(0, 8))

        ttk.Label(busqueda, text="Buscar:").pack(side="left", padx=(0, 5))

        self.busqueda_var = tk.StringVar()
        self.busqueda_var.trace_add("write", lambda *args: self._filtrar_registros())

        entry_busqueda = ttk.Entry(busqueda, textvariable=self.busqueda_var, width=40)
        entry_busqueda.pack(side="left", fill="x", expand=True)

        ttk.Button(busqueda,text="Limpiar búsqueda",command=lambda: self.busqueda_var.set("")).pack(side="left", padx=(5, 0))

        tabla_frame = ttk.LabelFrame(contenedor,text="Registros",padding=8)
        tabla_frame.pack(fill="both", expand=True)

        columnas = [self.id_field] + [nombre for nombre, _ in self.campos]

        self.tabla = ttk.Treeview(tabla_frame,columns=columnas,show="headings",selectmode="browse")

        for columna in columnas:
            texto = "ID" if columna == self.id_field else next(etiqueta for nombre, etiqueta in self.campos if nombre == columna)

            self.tabla.heading(columna, text=texto)
            self.tabla.column(columna, width=120, anchor="center")

        scrollbar_y = ttk.Scrollbar(tabla_frame,orient="vertical",command=self.tabla.yview)
        scrollbar_x = ttk.Scrollbar(tabla_frame,orient="horizontal",command=self.tabla.xview)

        self.tabla.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.tabla.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        tabla_frame.rowconfigure(0, weight=1)
        tabla_frame.columnconfigure(0, weight=1)

        self.tabla.bind("<<TreeviewSelect>>", self._seleccionar_registro)

    def _cargar_registros(self):
        # trae todos los registros del repositorio 
        self.registros_todos = self.repositorio.listar()
        self._filtrar_registros()

    def _filtrar_registros(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        texto = self.busqueda_var.get().strip().lower()

        columnas = [self.id_field] + [nombre for nombre, _ in self.campos]

        for registro in self.registros_todos:
            valores = [registro[columna] for columna in columnas]

            if texto and not any(texto in str(valor).lower() for valor in valores):
                continue

            self.tabla.insert("", "end", values=valores)

        self.registro_seleccionado = None

    def _seleccionar_registro(self, _event=None):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        item = self.tabla.item(seleccion[0])
        valores = item["values"]

        columnas = [self.id_field] + [nombre for nombre, _ in self.campos]

        self.registro_seleccionado = valores[0]

        for indice, (nombre, _) in enumerate(self.campos, start=1):
            self.entries[nombre].delete(0, tk.END)
            self.entries[nombre].insert(0, valores[indice])

    def _obtener_datos(self):
        return {
            nombre: entry.get().strip()
            for nombre, entry in self.entries.items()
        }

    def _validar(self, datos):
        campos_vacios = [
            etiqueta
            for nombre, etiqueta in self.campos
            if not datos[nombre]
        ]

        if campos_vacios:
            messagebox.showwarning(
                "Campos vacíos",
                "Debe completar todos los campos.\n\n"
                + "\n".join(f"- {campo}" for campo in campos_vacios)
            )
            return False

        # Validacion especiifica para el anio cuando existe.
        if "anio" in datos:
            if not datos["anio"].isdigit():
                messagebox.showwarning("Dato inválido","El año debe contener solamente números.")
        
                return False

            anio = int(datos["anio"])
            if anio < 1886 or anio > 2100:
                messagebox.showwarning("Dato inválido","Ingrese un año válido entre 1886 y 2100.")   

                return False

        return True

    def crear(self):
        datos = self._obtener_datos()

        if not self._validar(datos):
            return

        try:
            self.repositorio.crear(datos)
            messagebox.showinfo("Operación exitosa","Registro creado correctamente.")
            self.limpiar()
            self._cargar_registros()

        except Exception as error:
            messagebox.showerror("Error",f"No se pudo crear el registro.\n\n{error}")

    def actualizar(self):
        if self.registro_seleccionado is None:
            messagebox.showwarning("Selección requerida","Debe seleccionar un registro de la tabla antes de actualizar.")
            return

        datos = self._obtener_datos()

        if not self._validar(datos):
            return

        try:
            self.repositorio.actualizar(
                self.registro_seleccionado,
                datos
            )

            messagebox.showinfo("Operación exitosa","Registro actualizado correctamente.")

            self.limpiar()
            self._cargar_registros()

        except Exception as error:
            messagebox.showerror("Error",f"No se pudo actualizar el registro.\n\n{error}")

    def eliminar(self):
        if self.registro_seleccionado is None:
            messagebox.showwarning("Selección requerida","Debe seleccionar un registro de la tabla antes de eliminar.")
            return

        confirmar = messagebox.askyesno("Confirmar eliminación","¿Está seguro de eliminar el registro seleccionado?")

        if not confirmar:
            return

        try:
            self.repositorio.eliminar(self.registro_seleccionado)

            messagebox.showinfo("Operación exitosa","Registro eliminado correctamente.")

            self.limpiar()
            self._cargar_registros()

        except Exception as error:
            messagebox.showerror("Error",f"No se pudo eliminar el registro.\n\n{error}")

    def limpiar(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.tabla.selection_remove(self.tabla.selection())
        self.registro_seleccionado = None

import tkinter as tk
from tkinter import ttk,messagebox
import customtkinter as ctk

from inventory import registrar_producto, listar_productos, eliminar_producto


class InventarioApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Inventario Desktop | ECONODATA")
        self.geometry("1120x720")
        self.minsize(980, 650)
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        self.configure(fg_color="#F3F6FB")
        self.crear_estilos_tabla()
        self.crear_interfaz()
        self.cargar_productos()

    def crear_estilos_tabla(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Treeview", background="#FFFFFF",
            foreground="#263445", rowheight=30,
            fieldbackground="#FFFFFF", font=("Segoe UI", 10))
        estilo.configure("Treeview.Heading", background="#163A5F",
            foreground="white", font=("Segoe UI", 10, "bold"), padding=8)
        estilo.map("Treeview",
            background=[("selected", "#CDE7F0")],
            foreground=[("selected", "#163A5F")])

    def crear_interfaz(self):
        cabecera = ctk.CTkFrame(self, fg_color="#163A5F", corner_radius=16)
        cabecera.pack(fill="x", padx=22, pady=(22, 12))
        ctk.CTkLabel(cabecera, text="INVENTARIO DESKTOP",
            text_color="white", font=ctk.CTkFont(size=25, weight="bold")
        ).pack(anchor="w", padx=22, pady=(17, 2))
        ctk.CTkLabel(cabecera, text="Registro y consulta de productos",
            text_color="#D7E7F5", font=ctk.CTkFont(size=13)
        ).pack(anchor="w", padx=22, pady=(0, 17))
 
        formulario = ctk.CTkFrame(self, fg_color="white", corner_radius=16)
        formulario.pack(fill="x", padx=22, pady=10)
        ctk.CTkLabel(formulario, text="Registrar producto",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#163A5F"
        ).grid(row=0, column=0, columnspan=4,
               sticky="w", padx=18, pady=(16, 10))
 
        self.codigo = self.crear_campo(formulario, "Código", 1, 0)
        self.nombre = self.crear_campo(formulario, "Nombre", 1, 1)
        self.categoria = self.crear_campo(formulario, "Categoría", 1, 2)
        self.cantidad = self.crear_campo(formulario, "Cantidad", 1, 3)
        self.precio = self.crear_campo(
            formulario, "Precio unitario (S/)", 3, 0)
 
        ctk.CTkButton(formulario, text="＋ Registrar producto",
            command=self.guardar_producto, fg_color="#087E8B",
            hover_color="#06636D", height=38
        ).grid(row=3, column=1, padx=10, pady=(8, 18), sticky="ew")
        ctk.CTkButton(formulario, text="Limpiar",
            command=self.limpiar_formulario, fg_color="#E7EDF4",
            text_color="#163A5F", hover_color="#D5E0EA", height=38
        ).grid(row=3, column=2, padx=10, pady=(8, 18), sticky="ew")
        for col in range(4):
            formulario.grid_columnconfigure(col, weight=1)
 
        barra = ctk.CTkFrame(self, fg_color="transparent")
        barra.pack(fill="x", padx=22, pady=(8, 4))
        self.busqueda = ctk.CTkEntry(barra,
            placeholder_text="Buscar por código, nombre o categoría...",
            height=38)
        self.busqueda.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.busqueda.bind("<KeyRelease>", self.buscar_productos)
        ctk.CTkButton(barra, text="Actualizar",
            command=self.cargar_productos, width=120, height=38
        ).pack(side="left")
 
        contenedor = ctk.CTkFrame(self, fg_color="white", corner_radius=16)
        contenedor.pack(fill="both", expand=True, padx=22, pady=(8, 10))
        ctk.CTkLabel(contenedor, text="Productos registrados",
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color="#163A5F"
        ).pack(anchor="w", padx=16, pady=(14, 8))
 
        columnas = ("id", "codigo", "nombre", "categoria", "cantidad", "precio")
        self.tabla = ttk.Treeview(contenedor, columns=columnas,
                                  show="headings", height=10)
        titulos = {"id":"ID", "codigo":"Código", "nombre":"Producto",
            "categoria":"Categoría", "cantidad":"Stock", "precio":"Precio (S/)"}
        anchos = {"id":50, "codigo":110, "nombre":230,
            "categoria":170, "cantidad":90, "precio":120}
        for col in columnas:
            self.tabla.heading(col, text=titulos[col])
            self.tabla.column(col, width=anchos[col], anchor="center")
        self.tabla.pack(fill="both", expand=True, padx=14, pady=(0, 10))
 
        pie = ctk.CTkFrame(self, fg_color="transparent")
        pie.pack(fill="x", padx=22, pady=(0, 18))
        self.estado = ctk.CTkLabel(pie, text="Listo", text_color="#526579")
        self.estado.pack(side="left")
        ctk.CTkButton(pie, text="Eliminar seleccionado",
            command=self.borrar_producto, fg_color="#C0392B",
            hover_color="#962D22", width=180
        ).pack(side="right")

    def crear_campo(self, padre, etiqueta, fila, columna):
        bloque = ctk.CTkFrame(padre, fg_color="transparent")
        bloque.grid(row=fila, column=columna, padx=10, pady=6, sticky="ew")
        ctk.CTkLabel(bloque, text=etiqueta,
            text_color="#526579").pack(anchor="w")
        entrada = ctk.CTkEntry(bloque, height=36)
        entrada.pack(fill="x", pady=(4, 0))
        return entrada


    def guardar_producto(self):
        codigo = self.codigo.get().strip()
        nombre = self.nombre.get().strip()
        categoria = self.categoria.get().strip()
        cantidad_txt = self.cantidad.get().strip()
        precio_txt = self.precio.get().strip().replace(",", ".")
 
        if not all([codigo, nombre, categoria, cantidad_txt, precio_txt]):
            messagebox.showwarning("Datos incompletos",
                "Completa todos los campos antes de registrar.")
            return
        try:
            cantidad = int(cantidad_txt)
            precio = float(precio_txt)
            if cantidad < 0 or precio < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Datos inválidos",
                "Cantidad debe ser entero >= 0 y precio número >= 0.")
            return
 
        try:
            registrar_producto(codigo, nombre, categoria, cantidad, precio)
        except Exception as error:
            if "UNIQUE constraint failed" in str(error):
                messagebox.showerror("Código duplicado",
                    "Ya existe un producto con ese código.")
            else:
                messagebox.showerror("Error al guardar", str(error))
            return
 
        self.limpiar_formulario()
        self.cargar_productos()
        messagebox.showinfo("Registro exitoso",
            f"El producto {nombre} fue registrado.")
 
    def cargar_productos(self, filtro=""):
            for item in self.tabla.get_children():
                self.tabla.delete(item)
            for producto in listar_productos(filtro):
                self.tabla.insert("", "end", values=(
                    producto["id"], producto["codigo"], producto["nombre"],
                    producto["categoria"], producto["cantidad"],
                    f'{producto["precio"]:.2f}'))
            self.estado.configure(
                text=f"Productos visibles: {len(self.tabla.get_children())}")

    def buscar_productos(self, _evento=None):
        self.cargar_productos(self.busqueda.get())
 
    def limpiar_formulario(self):
        for campo in (self.codigo, self.nombre, self.categoria,
                      self.cantidad, self.precio):
            campo.delete(0, "end")
        self.codigo.focus()
 
    def borrar_producto(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Selecciona un producto",
                "Haz clic en una fila antes de eliminar.")
            return
        valores = self.tabla.item(seleccion[0], "values")
        producto_id, nombre = int(valores[0]), valores[2]
        confirmar = messagebox.askyesno("Confirmar eliminación",
            f"¿Deseas eliminar el producto {nombre}?")
        if confirmar:
            eliminar_producto(producto_id)
            self.cargar_productos(self.busqueda.get())
            messagebox.showinfo("Eliminación", "El producto fue eliminado.")

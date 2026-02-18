"""
=========================================
 SISTEMA DE GESTIÓN DE INVENTARIO
 Tienda: TODO SHOP
 Versión con almacenamiento en archivo
=========================================

Este programa permite gestionar productos usando:
- Programación Orientada a Objetos (POO)
- Almacenamiento en archivo de texto
- Manejo de excepciones
"""

# Importamos el módulo os
# Sirve para verificar si el archivo existe
import os


# ==============================
# CLASE PRODUCTO
# ==============================

class Producto:
    """
    Esta clase representa un producto individual del inventario.
    Contiene los atributos básicos de cada producto.
    """

    # Constructor: se ejecuta cuando se crea un nuevo objeto Producto
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id = id_producto      # Identificador único del producto
        self.nombre = nombre       # Nombre del producto
        self.cantidad = cantidad   # Cantidad disponible en inventario
        self.precio = precio       # Precio del producto

    # Método para mostrar la información del producto en pantalla
    def mostrar(self):
        print(f"ID: {self.id} | Nombre: {self.nombre} | "
              f"Cantidad: {self.cantidad} | Precio: ${self.precio:.2f}")

    # Método que convierte el producto en texto
    # Se usa para guardar la información en el archivo
    def convertir_a_texto(self):
        return f"{self.id},{self.nombre},{self.cantidad},{self.precio}\n"


# ==============================
# CLASE INVENTARIO
# ==============================

class Inventario:
    """
    Esta clase gestiona todos los productos.
    Controla:
    - Carga desde archivo
    - Guardado en archivo
    - Operaciones CRUD (Crear, Leer, Actualizar, Eliminar)
    """

    # Constructor de la clase
    def __init__(self, archivo="inventario.txt"):
        self.lista_productos = []   # Lista donde se guardan los objetos Producto
        self.archivo = archivo      # Nombre del archivo donde se almacenan los datos
        self.cargar_desde_archivo() # Se ejecuta automáticamente al iniciar

    # ---------------------------------
    # CARGAR INVENTARIO DESDE ARCHIVO
    # ---------------------------------
    def cargar_desde_archivo(self):
        """
        Lee el archivo inventario.txt y reconstruye
        la lista de productos al iniciar el programa.
        """
        try:
            # Si el archivo no existe, lo crea vacío
            if not os.path.exists(self.archivo):
                open(self.archivo, "w").close()
                print("📁 Archivo inventario.txt creado automáticamente.")
                return

            # Abrimos el archivo en modo lectura
            with open(self.archivo, "r") as f:
                for linea in f:
                    datos = linea.strip().split(",")

                    # Verificamos que la línea tenga los 4 datos necesarios
                    if len(datos) == 4:
                        id_producto = int(datos[0])
                        nombre = datos[1]
                        cantidad = int(datos[2])
                        precio = float(datos[3])

                        # Creamos el objeto producto
                        producto = Producto(id_producto, nombre, cantidad, precio)

                        # Lo agregamos a la lista
                        self.lista_productos.append(producto)

            print("📂 Inventario cargado correctamente.")

        # Manejo de errores
        except FileNotFoundError:
            print("⚠ Error: Archivo no encontrado.")
        except PermissionError:
            print("⚠ Error: No tiene permisos para leer el archivo.")
        except Exception as e:
            print(f"⚠ Error inesperado: {e}")

    # ---------------------------------
    # GUARDAR INVENTARIO EN ARCHIVO
    # ---------------------------------
    def guardar_en_archivo(self):
        """
        Guarda toda la lista actual de productos
        sobrescribiendo el archivo.
        """
        try:
            # Abrimos el archivo en modo escritura
            with open(self.archivo, "w") as f:
                for producto in self.lista_productos:
                    # Escribimos cada producto en el archivo
                    f.write(producto.convertir_a_texto())

            print("💾 Inventario guardado correctamente.")

        except PermissionError:
            print("⚠ Error: No tiene permisos para escribir en el archivo.")
        except Exception as e:
            print(f"⚠ Error inesperado al guardar: {e}")

    # ---------------------------------
    # AGREGAR PRODUCTO
    # ---------------------------------
    def agregar_producto(self):
        """
        Permite ingresar un nuevo producto.
        Verifica que el ID no exista.
        Guarda automáticamente en el archivo.
        """
        try:
            id_producto = int(input("Ingrese ID del producto: "))

            # Verificamos que no exista el ID
            for producto in self.lista_productos:
                if producto.id == id_producto:
                    print("⚠ Error: El ID ya existe.")
                    return

            nombre = input("Ingrese nombre del producto: ")
            cantidad = int(input("Ingrese cantidad: "))
            precio = float(input("Ingrese precio: "))

            # Creamos el nuevo producto
            nuevo_producto = Producto(id_producto, nombre, cantidad, precio)

            # Lo agregamos a la lista
            self.lista_productos.append(nuevo_producto)

            # Guardamos cambios en el archivo
            self.guardar_en_archivo()

            print("✅ Producto agregado correctamente.")

        except ValueError:
            print("⚠ Error: Datos inválidos.")

    # ---------------------------------
    # ELIMINAR PRODUCTO
    # ---------------------------------
    def eliminar_producto(self):
        """
        Busca un producto por ID y lo elimina.
        Luego actualiza el archivo.
        """
        try:
            id_producto = int(input("Ingrese ID a eliminar: "))

            for producto in self.lista_productos:
                if producto.id == id_producto:
                    self.lista_productos.remove(producto)
                    self.guardar_en_archivo()
                    print("🗑 Producto eliminado.")
                    return

            print("⚠ Producto no encontrado.")

        except ValueError:
            print("⚠ ID inválido.")

    # ---------------------------------
    # ACTUALIZAR PRODUCTO
    # ---------------------------------
    def actualizar_producto(self):
        """
        Permite modificar cantidad y precio
        de un producto existente.
        """
        try:
            id_producto = int(input("Ingrese ID a actualizar: "))

            for producto in self.lista_productos:
                if producto.id == id_producto:
                    producto.cantidad = int(input("Nueva cantidad: "))
                    producto.precio = float(input("Nuevo precio: "))
                    self.guardar_en_archivo()
                    print("✏ Producto actualizado.")
                    return

            print("⚠ Producto no encontrado.")

        except ValueError:
            print("⚠ Datos inválidos.")

    # ---------------------------------
    # BUSCAR PRODUCTO
    # ---------------------------------
    def buscar_producto(self):
        """
        Busca productos por nombre
        (permite coincidencias parciales).
        """
        nombre_buscar = input("Ingrese nombre a buscar: ").lower()
        encontrado = False

        for producto in self.lista_productos:
            if nombre_buscar in producto.nombre.lower():
                producto.mostrar()
                encontrado = True

        if not encontrado:
            print("⚠ No se encontraron coincidencias.")

    # ---------------------------------
    # MOSTRAR INVENTARIO
    # ---------------------------------
    def mostrar_inventario(self):
        """
        Muestra todos los productos actuales.
        """
        if not self.lista_productos:
            print("📦 Inventario vacío.")
        else:
            print("\n📋 Inventario actual:")
            for producto in self.lista_productos:
                producto.mostrar()


# ==============================
# FUNCIÓN MENÚ PRINCIPAL
# ==============================

def menu():
    """
    Función principal del programa.
    Muestra el menú interactivo y
    permite seleccionar opciones.
    """

    inventario = Inventario()

    while True:
        print("\n===============================")
        print("     🛍️  TODO SHOP")
        print("===============================")
        print("1. Agregar producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto")
        print("5. Mostrar inventario")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            inventario.agregar_producto()
        elif opcion == "2":
            inventario.eliminar_producto()
        elif opcion == "3":
            inventario.actualizar_producto()
        elif opcion == "4":
            inventario.buscar_producto()
        elif opcion == "5":
            inventario.mostrar_inventario()
        elif opcion == "6":
            print("👋 Gracias por usar el sistema.")
            break
        else:
            print("⚠ Opción inválida.")


# Punto de entrada del programa
# Solo se ejecuta si el archivo se corre directamente
if __name__ == "__main__":
    menu()

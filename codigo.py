
# NODO (LISTA ENLAZADA)
class NodoProducto:
    def __init__(self, producto):
        self.producto = producto  # Diccionario
        self.siguiente = None


# ESTANTERÍA (LISTA ENLAZADA)
class Estanteria:
    def __init__(self, nombre):
        self.nombre = nombre
        self.cabeza = None

    def agregar_producto(self, producto):
        """Agrega un producto al inicio de la lista enlazada"""
        nuevo = NodoProducto(producto)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    def buscar_producto(self, nombre):
        """Búsqueda lineal de un producto"""
        actual = self.cabeza
        while actual:
            if actual.producto["nombre"].lower() == nombre.lower():
                return actual
            actual = actual.siguiente
        return None



# ALMACÉN (GRAFO)

class Almacen:
    def __init__(self):
        self.estanterias = {}
        self.grafo = {}

    def agregar_estanteria(self, nombre):
        self.estanterias[nombre] = Estanteria(nombre)
        self.grafo[nombre] = []

    def conectar_estanterias(self, e1, e2):
        """Conexión bidireccional entre estanterías"""
        self.grafo[e1].append(e2)
        self.grafo[e2].append(e1)

    
    # CARGA INICIAL DE DATOS
    
    def cargar_datos(self):
        datos = {
            "Estantería A": [
                {"nombre": "Chocolate Amargo Clásico", "cantidad": 69, "precio": 3.91},
                {"nombre": "Leche Entera", "cantidad": 63, "precio": 2.74}, 
                {"nombre": "Galletas Digestive","cantidad": 84,"precio": 3.66},
                {"nombre": "Frutos Secos Pistachos","cantidad": 95,"precio": 3.42},

            ],
            "Estantería B": [
                {"nombre": "Leche Entera", "cantidad": 115, "precio": 1.22},
                {"nombre": "Arroz Redondo", "cantidad": 102, "precio": 1.71}
                
                
            ],
            "Estantería C": [
                {"nombre": "Café Brasil Natural", "cantidad": 95, "precio": 7.42},
                {"nombre": "Leche Entera","cantidad": 63,"precio": 2.74}
            
            ],
            "Estantería D": [
                {"nombre": "Arroz Basmati", "cantidad": 91, "precio": 4.03},
                {"nombre": "Legumbres Garbanzos","cantidad": 15,"precio": 3.77},
            ]
                }       

        # Crear estanterías y añadir productos
        for nombre, productos in datos.items():
            self.agregar_estanteria(nombre)
            for p in productos:
                self.estanterias[nombre].agregar_producto(p)

        # Conectar estanterías (grafo simple)
        nombres = list(self.estanterias.keys())
        for i in range(len(nombres) - 1):
            self.conectar_estanterias(nombres[i], nombres[i+1])

    
    # 1. ENTRADA DE PRODUCTOS

    def entrada_producto(self):
        nombre = input("Nombre del producto: ")
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))
        estanteria = input("Estantería: ")

        if estanteria in self.estanterias:
            producto = {"nombre": nombre, "cantidad": cantidad, "precio": precio}
            self.estanterias[estanteria].agregar_producto(producto)
            print("Producto añadido con éxito")
        else:
            print(" Estantería no existe")

    
    # 2. SALIDA DE PRODUCTOS
    
    def salida_producto(self):
        nombre = input("Producto a retirar: ")
        cantidad_retirar = int(input("Cantidad a retirar: "))

        for est in self.estanterias.values():
            nodo = est.buscar_producto(nombre)

            if nodo:
                if nodo.producto["cantidad"] >= cantidad_retirar:
                    nodo.producto["cantidad"] -= cantidad_retirar
                    print(" Operación exitosa")
                else:
                    print(" No hay suficientes unidades")
                return

        print(" Producto no encontrado")

    
    # 3. BUSCAR PRODUCTO (LINEAL)
    
    def buscar_producto(self):
        nombre = input("Producto a buscar: ")

        for nombre_est, est in self.estanterias.items():
            nodo = est.buscar_producto(nombre)

            if nodo:
                print(f" Encontrado en {nombre_est}")
                print(f"Cantidad: {nodo.producto['cantidad']}")
                print(f"Precio: {nodo.producto['precio']}")
                return

        print(" Producto no encontrado")

    
    # 4. ESTADO DEL ALMACÉN
    
    def estado_almacen(self):
        valor_total = 0

        for nombre, est in self.estanterias.items():
            actual = est.cabeza
            total_productos = 0

            print(f"\n {nombre}")

            while actual:
                p = actual.producto
                total_productos += p["cantidad"]
                valor_total += p["cantidad"] * p["precio"]

                print(f"- {p['nombre']} | Cantidad: {p['cantidad']}")
                actual = actual.siguiente

            print(f"Total en estantería: {total_productos}")

        print(f"\n Valor total del almacén: {valor_total:.2f}")

    
    # 5. TRANSFERENCIA ENTRE ESTANTERÍAS
    
    def transferir_producto(self):
        nombre = input("Producto a transferir: ")
        origen = input("Estantería origen: ")
        destino = input("Estantería destino: ")
        cantidad = int(input("Cantidad a transferir: "))

        if origen not in self.estanterias or destino not in self.estanterias:
            print(" Estantería inválida")
            return

        nodo_origen = self.estanterias[origen].buscar_producto(nombre)

        if nodo_origen and nodo_origen.producto["cantidad"] >= cantidad:
            # Restar en origen
            nodo_origen.producto["cantidad"] -= cantidad

            # Buscar en destino
            nodo_destino = self.estanterias[destino].buscar_producto(nombre)

            if nodo_destino:
                nodo_destino.producto["cantidad"] += cantidad
            else:
                nuevo = {
                    "nombre": nombre,
                    "cantidad": cantidad,
                    "precio": nodo_origen.producto["precio"]
                }
                self.estanterias[destino].agregar_producto(nuevo)

            print(" Transferencia realizada")
        else:
            print(" No hay suficiente stock")



# MENÚ PRINCIPAL

def menu():
    almacen = Almacen()
    almacen.cargar_datos()

    while True:
        print("\n¡MENÚ ALMACÉN!")
        print("1. Entrada de productos")
        print("2. Salida de productos")
        print("3. Buscar producto")
        print("4. Estado del almacén")
        print("5. Transferir producto")
        print("6. Salir")

        opcion = input("Seleccione opción: ")

        if opcion == "1":
            almacen.entrada_producto()
        elif opcion == "2":
            almacen.salida_producto()
        elif opcion == "3":
            almacen.buscar_producto()
        elif opcion == "4":
            almacen.estado_almacen()
        elif opcion == "5":
            almacen.transferir_producto()
        elif opcion == "6":
            print("Graciaspor su vistia al almacén")
            break
        else:
            print("Opción inválida")


# Ejecutar programa
menu()
def agregar_producto(inventario):
    nombre = input("Nombre del producto: ")
    while True:
        try:
            cantidad = int(input("Cantidad: "))
            if cantidad <= 0:
                print("La cantidad debe ser positiva.")
                continue
            break
        except ValueError:
            print("Ingrese un número válido.")
    while True:
        try:
            precio = float(input("Precio: "))
            if precio <= 0:
                print("El precio debe ser positivo.")
                continue
            break
        except ValueError:
            print("Ingrese un número válido.")
    inventario.append({'nombre': nombre, 'cantidad': cantidad, 'precio': precio})
    print("Producto agregado.")

def ver_inventario(inventario):
    if not inventario:
        print("Inventario vacío.")
        return
    for prod in inventario:
        total = prod['cantidad'] * prod['precio']
        print(f"Nombre: {prod['nombre']}, Cantidad: {prod['cantidad']}, Precio: {prod['precio']:.2f}, Total: {total:.2f}")

def buscar_producto(inventario, nombre):
    for prod in inventario:
        if prod['nombre'].lower() == nombre.lower():
            total = prod['cantidad'] * prod['precio']
            print(f"Nombre: {prod['nombre']}, Cantidad: {prod['cantidad']}, Precio: {prod['precio']:.2f}, Total: {total:.2f}")
            return
    print("Producto no encontrado.")

def actualizar_cantidad(inventario, nombre):
    for prod in inventario:
        if prod['nombre'].lower() == nombre.lower():
            while True:
                try:
                    nueva_cantidad = int(input("Nueva cantidad: "))
                    if nueva_cantidad <= 0:
                        print("La cantidad debe ser positiva.")
                        continue
                    prod['cantidad'] = nueva_cantidad
                    print("Cantidad actualizada.")
                    return
                except ValueError:
                    print("Ingrese un número válido.")
    print("Producto no encontrado.")

def eliminar_producto(inventario, nombre):
    for i, prod in enumerate(inventario):
        if prod['nombre'].lower() == nombre.lower():
            inventario.pop(i)
            print("Producto eliminado.")
            return
    print("Producto no encontrado.")

def menu():
    inventario = []
    while True:
        print("\nMenú:")
        print("1. Agregar producto")
        print("2. Ver inventario")
        print("3. Buscar producto")
        print("4. Actualizar cantidad")
        print("5. Eliminar producto")
        print("6. Salir")
        opcion = input("Elige una opción: ")
        if opcion == '1':
            agregar_producto(inventario)
        elif opcion == '2':
            ver_inventario(inventario)
        elif opcion == '3':
            nombre = input("Nombre del producto a buscar: ")
            buscar_producto(inventario, nombre)
        elif opcion == '4':
            nombre = input("Nombre del producto a actualizar: ")
            actualizar_cantidad(inventario, nombre)
        elif opcion == '5':
            nombre = input("Nombre del producto a eliminar: ")
            eliminar_producto(inventario, nombre)
        elif opcion == '6':
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()

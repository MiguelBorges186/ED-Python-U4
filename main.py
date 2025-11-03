from MyLinkedList import MyLinkedList

def menu():
    print("\n=== MENÚ LINKED LIST ===")
    print("1. Agregar nodo (al final)")
    print("2. Insertar nodo en posición")
    print("3. Mostrar lista")
    print("4. Buscar valor")
    print("5. Obtener elemento por índice")
    print("6. Actualizar valor")
    print("7. Eliminar nodo")
    print("8. Contar nodos")
    print("9. Vaciar lista")
    print("10. Salir")
    return input("Seleccione una opción: ")

# Crear lista enlazada
lista = MyLinkedList()

while True:
    opcion = menu()

    if opcion == "1":
        dato = input("Ingrese el dato a agregar: ")
        lista.append(dato)
        print(" Nodo agregado al final.")

    elif opcion == "2":
        try:
            pos = int(input("Posición (0-index): "))
            dato = input("Dato a insertar: ")
            lista.insert_at_position(pos, dato)
            print(" Nodo insertado correctamente.")
        except Exception as e:
            print(f" Error: {e}")

    elif opcion == "3":
        print("\nLista actual:")
        print(lista.display())

    elif opcion == "4":
        dato = input("Dato a buscar: ")
        pos = lista.search(dato)
        if pos != -1:
            print(f" Dato encontrado en posición {pos}.")
        else:
            print(" Dato no encontrado.")

    elif opcion == "5":
        try:
            pos = int(input("Ingrese la posición (0-index): "))
            print(f" Elemento en posición {pos}: {lista.get(pos)}")
        except Exception as e:
            print(f" Error: {e}")

    elif opcion == "6":
        viejo = input("Dato a reemplazar: ")
        nuevo = input("Nuevo valor: ")
        if lista.update(viejo, nuevo):
            print(" Valor actualizado.")
        else:
            print(" No se encontró el dato.")

    elif opcion == "7":
        dato = input("Dato a eliminar: ")
        if lista.remove(dato):
            print(" Nodo eliminado correctamente.")
        else:
            print(" Dato no encontrado.")

    elif opcion == "8":
        print(f" La lista contiene {lista.count()} nodos.")

    elif opcion == "9":
        lista.clear()
        print(" Lista vaciada correctamente.")

    elif opcion == "10":
        print(" Saliendo del programa...")
        break

    else:
        print(" Opción no válida. Intente de nuevo.")

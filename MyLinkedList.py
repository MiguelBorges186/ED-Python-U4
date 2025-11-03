

class Node:
    """Representa un nodo de la lista enlazada."""
    def __init__(self, data):
        self.data = data
        self.next = None


class MyLinkedList:
    """Implementación de una lista simplemente enlazada."""
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, data):
        """Agrega un nodo al final de la lista."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1

    def insert_at_start(self, data):
        """Inserta un nodo al principio de la lista."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def insert_at_position(self, index, data):
        """Inserta un nodo en una posición específica (0-index)."""
        if index < 0 or index > self.size:
            raise IndexError("Índice fuera de rango.")
        if index == 0:
            self.insert_at_start(data)
            return
        new_node = Node(data)
        current = self.head
        for _ in range(index - 1):
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self.size += 1

    def display(self):
        """Devuelve una representación visual de la lista."""
        current = self.head
        result = ""
        while current:
            result += f"[ {current.data} ] -> "
            current = current.next
        return result + "None"

    def search(self, data):
        """Busca un valor y devuelve su posición (0-index)."""
        current = self.head
        position = 0
        while current:
            if current.data == data:
                return position
            current = current.next
            position += 1
        return -1

    def get(self, index):
        """Obtiene el valor del nodo en una posición específica."""
        if index < 0 or index >= self.size:
            raise IndexError("Índice fuera de rango.")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.data

    def count(self):
        """Devuelve el número total de nodos."""
        return self.size

    def update(self, old_data, new_data):
        """Actualiza el valor de un nodo existente."""
        current = self.head
        while current:
            if current.data == old_data:
                current.data = new_data
                return True
            current = current.next
        return False

    def remove(self, data):
        """Elimina el primer nodo que contiene el valor especificado."""
        current = self.head
        previous = None
        while current:
            if current.data == data:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                self.size -= 1
                return True
            previous = current
            current = current.next
        return False

    def clear(self):
        """Elimina todos los nodos de la lista."""
        self.head = None
        self.size = 0

    def is_empty(self):
        """Verifica si la lista está vacía."""
        return self.head is None

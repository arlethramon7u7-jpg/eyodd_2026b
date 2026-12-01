#Importando clase Node
from s02t0201_linked_list import Node

# Definiendo la clase Node directamente
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:

    # Constructor
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

# Busqueda de datos en la lista
    def search (self, data):
        if not self.head:
            return None

        current = self.head
        while current:
            if current.data.lower() == data.lower():
                return current.data
            current = current.next
        return None

    # Metodo de insercion de nodo en la lista
    def append(self, data):
        new_node = Node(data)

        # Si hay un Tail, el nuevo nodo se agrega al final
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node

        # Si no hay tail
        else:
            self.tail = new_node
            self.head = new_node

        # Se incrementa size en 1
        self.size += 1

    # Insertando en posicion intermedia
    # [A-->B-->C]
    # [1  2  3]
    # size = 3
    def append_at_location(self, data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        # Crear un nuevo nodo
        new_node = Node(data)

        # Insertar al inicio
        if index == 1:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node

            # Incremento en 1 al tamaño
            self.size += 1
            return

        # Creando variable de control
        # para las inserciones intermedias
        current = self.head
        prev = None
        position = 1

        # Traversal (recorrido)
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        # llega a la posicion
        # estoy al final?
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # Si llegamos a una posicion intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1

    # Imprimir lista
    def print_list(self):
        current = self.head

        while current:
            print(current.data)
            current = current.next


# 1 Creo una funcion principal
def main():

    # Creando instancia de una lista enlazada
    my_list = SinglyLinkedList()

    # Agregando elementos a la lista
    my_list.append("strong bread flour")
    my_list.append("fresh baker's yeast")
    my_list.append("sugar")
    my_list.append("eggs")

    # Imprimir lista
    my_list.print_list()

    print("\n--- insertando dato intermedio ---")

    my_list.append_at_location("sal", 2)

    my_list.print_list()

    print("\n--- probando la funcion de busqueda ---")
    # Probando la funcion de busqueda dentro del scope correcto
    data_to_search = ["sal", "pepper", "sugar"]
    for data in data_to_search:
        found_value = my_list.search(data)
        if found_value:
            print(f"👌Se encontro en la lista: {found_value}")
        else:
            print(f"⛔Elemento no encontrado: {data}")

# Evaluo el valor de __name__
if __name__ == "__main__":
    main()
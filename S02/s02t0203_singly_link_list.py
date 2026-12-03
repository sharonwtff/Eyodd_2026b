# Importando nodo
from s02t0107_1d_linked_list import Node 
# Creando la clase de una lista enlaza

class SinglyLinkList:
    # constructor 
    def __init__ (self):
        self.head = None
        self.tail= None
        self.size = 0

    #busqueda de datos en una lista 
    def search(self, data):
        for value in self.head.iter():
            if value.lower()== data.lower(): 
                return value
        return None

    # metodo de inserción de nodo en la lista 
    def append(self, data):
        # Creo el nodo cada q se insertA un dato
        new_node = Node(data)

        # Si hay un tail, en nuevo nodo
        #pasa a ser el nuevo teil
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        #
        else:
            self.tail = new_node
            self.head = new_node
        # se incrementa size en 1
        self.size += 1

    # insertando en posición intermedia 
    def append_at_location(self,data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        #crear un nuevo nodo
        new_node = Node(data)
        # insertar al inicio de la lista
        if index == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail == None:
                self.tail = new_node
            # aumenta en 1 el tamaño
            self.size += 1
            return

        #creando variables de control 
        # para las secciones intermedias
        current = self.head
        prev = None
        position = 1

        #traversal (recorrido)
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1
        #llegando a la posición
        # Estoy al final ?
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # Si llegamos a una posición 
        #intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1

    #borrando el primer npdp en la lista
    def delete_first_node(self):
        #esta la lista vacia
        if self.head is None:
            print("La lista esta vacia no se puede eliminar el nodo")
            return None
        deleted_data=self.head.data
        self.head=self.head.next
        #quedo la lista vacia ahora?
        if self.head is None:
            self.tail=None
        #actualizando propiedad size
        self.size -= 1 
        #retornamos el dato del nodo que borramos
        return deleted_data

    def delete_last_node(self):
        #si la lista esta vacia no se puede borrar
        if self.head is None:
            print("La lista esta vacia no se puede eliminar el ultimo nodo")
            return None
        #si la lista tiene solo un elemento 
        if self.head.next is None:
            deleted_data=self.head.data
            self.head=None
            self.size-=1
            return deleted_data
        #cuando la listaa tiene mas de un nodo
        current = self.head
        #recorrerlo
        while current.next.next:
            current = current.next
        #borrar el ultimo nodo
        deleted_data = current.next.data
        self.tail=None
        current.next = None

        self.size -= 1
        return deleted_data

    def delete_by_value(self, data):
        if self.head is None:
            return None
        if self.head.data == data:
            deleted_data = self.head.data
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self.size -= 1
            return deleted_data
        current = self.head
        prev = None
        while current is not None and current.data != data:
            prev = current
            current = current.next
        if current is None:
            return None
        deleted_data = current.data
        prev.next = current.next
        if current == self.tail:
            self.tail = prev
        self.size -= 1
        return deleted_data

    # funcion de impresión
    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

# 1 Creo funcion principal
def main():
    # creando una instancia de una lista enlazada
    my_list = SinglyLinkList()
    
    # agregar elemntos a la lista 
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("sugar")
    my_list.append("Eggs")
    #recorrer la lista 

    # Borrando el primer nodo de la lista
    del_value = my_list.delete_by_value("Eggs")
  
    if del_value is not None:
        print(f"✔️Se borro existosamente el valor {del_value}")
    else:
        print("❌No se encontro valor a borrar: ")
    # Imprimiendo lista
    print("\n----------------")
    my_list.print_list()

    print("\n--- Insertando dato intermedio ---")

    my_list.append_at_location("salt", 2)

    my_list.print_list()

    #probando la funcion de busqueda
    data_to_search =["salt","pepper","sugar"]
    for data in data_to_search:
        found_value=my_list.search(data)
        if found_value:
            print(f"se encontro en la lista:{found_value}")
        else:
            print(f"elemento no encontrado en la lista:{data}")

# Evaluo el valor de __name__
if __name__ == "__main__":
    main()
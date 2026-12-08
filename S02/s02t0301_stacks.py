#importar el elemento nodo 
from s02t0107_1d_linked_list import Node 

class Stack:       

    #constructor 
    def __init__(self):
        self.top = None
        self.size = 0

    #Verifica si esta vacio 
    #Si la lista  esta vacio debe retornar verdadero
    #verdadero
    def is_empty(self):
        return self.size==0

    #metodo push
    def push(self, data):
        new_node=Node(data)    
        new_node.next=self.top
        self.top=new_node
        self.size += 1
        
    #metodo pop
    def pop(self):
        if self.is_empty():
            return None
        popped_value = self.top.data
        self.top = self.top.next
        self.size -=1
        return popped_value 

    #peek(
    #la operacion peek nos permite inspeccionar el elemento del top
    #sin retirarlo
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    #borrado de la pila
    def clear(self):
        self.top= None
        self.size=0

    #retorna el tamaño de la pila    
    def get_size(self):
        return self.size

    #imprima el stack
    def print_stack(self):

        current=self.top 
        stack_values=[]
        while current:
            stack_values.append(current.data)
            current=current.next
        print(stack_values)

#crear funcion principal
def main():
    #creo stack
    book_stack=Stack()
    #Agregar
    book_stack.push("investor coach")
    book_stack.push("vivir de las fibras")
    book_stack.push("Pequeño Cerdo Capitalista")
    book_stack.push("Money coach")
    book_stack.push("Padre rico padre pobre")
    #orden para leer los libros
    print("Orden para volverte un maestra")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden ")
    while not book_stack.is_empty():
        print(book_stack.pop())


if __name__ == "__main__":
    main()
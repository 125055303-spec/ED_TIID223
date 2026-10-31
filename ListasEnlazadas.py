class Nodo:
    def __init__(self, numero):
        # Valor que tendrá el nodo
        self.numero = numero
        self.siguiente = None


class ListaEnlazada:
    def __init__(self):
        self.cabeza = None

    def insertarIzquierda(self, num):
        # Se define el nuevo nodo
        nuevoNodo = Nodo(num)

        # Si la lista está vacía, será el primer nodo
        if self.cabeza is None:
            self.cabeza = nuevoNodo
            return

        # El nuevo nodo apunta al primer nodo actual
        nuevoNodo.siguiente = self.cabeza

        # El nuevo nodo se convierte en la cabeza
        self.cabeza = nuevoNodo

    def insertarDerecha(self, num):
        # Se define el nuevo nodo
        nuevoNodo = Nodo(num)

        # Si la lista está vacía
        if self.cabeza is None:
            self.cabeza = nuevoNodo
            return

        # Referencia al primer nodo
        actual = self.cabeza

        # Recorrer hasta el último nodo
        while actual.siguiente is not None:
            actual = actual.siguiente

        # Enlazar el último nodo con el nuevo
        actual.siguiente = nuevoNodo

    def eliminarIzquierda(self):
        # Si la lista está vacía, no hay nada que eliminar
        if self.cabeza is None:
            print("La lista está vacía")
            return

        # La cabeza pasa a ser el segundo nodo
        self.cabeza = self.cabeza.siguiente

    def eliminarDerecha(self):
        # Si la lista está vacía, no hay nada que eliminar
        if self.cabeza is None:
            print("La lista está vacía")
            return

        # Si solo hay un nodo, la lista queda vacía
        if self.cabeza.siguiente is None:
            self.cabeza = None
            return

        # Recorrer hasta el penúltimo nodo
        actual = self.cabeza
        while actual.siguiente.siguiente is not None:
            actual = actual.siguiente

        # Desenlazar el último nodo
        actual.siguiente = None

    def imprimirLista(self):
        # Referencia temporal
        actual = self.cabeza

        # Recorrer e imprimir la lista
        while actual is not None:
            print(actual.numero, "→", end=" ")
            actual = actual.siguiente

        print("None")


# Crear la lista enlazada
miLista = ListaEnlazada()

miLista.insertarDerecha(2)
miLista.insertarDerecha(3)
miLista.insertarDerecha(4)
miLista.insertarDerecha(8)

#Imprimir lista original

print("Lista original:")
miLista.imprimirLista()        

#Eliminar por la izquierda
miLista.eliminarIzquierda()
print("Después de eliminar al inicio:")
miLista.imprimirLista()     

#Eliminar por la derecha
miLista.eliminarDerecha()
print("Después de eliminar al final:")
miLista.imprimirLista()       
# clase Nodo
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

# Clase lista
class ListaEnlazada:
    # Inicializo la lista vacía  
    def __init__(self):
        self.cabeza = None
    
    # Verifico si la lista está vacía 
    def esta_vacia(self):
        return self.cabeza is None
    
   # Crear lista  
    def crear_lista(self):
        try:
            cantidad = int(input("Ingrese la cantidad de elementos para la lista: "))
            for i in range(cantidad):
                elemento = input(f"Ingrese el elemento {i+1}: ")
                self.insertar_final(elemento) # Inserto al final de la lista cada elemento sucesivamente
            print(f"Lista creada con {cantidad} elementos.")
        except ValueError:
            print("Error: Debe ingresar un número válido.")
    
    # Mostrar lista
    def mostrar_lista(self):
        if self.esta_vacia():
            print("La lista está vacía.")
            return
        
        actual = self.cabeza  # comienzo desde el primer nodo
         # Recorro la lista y voy acumulando los elementos en una lista para mostrarlos
        elementos = [] 
        while actual:                               # mientras haya un nodo actual
            elementos.append(str(actual.dato))      # agrego el dato del nodo actual a la lista de elementos
            actual = actual.siguiente               # avanzo al siguiente nodo
        print("Lista: " + " -> ".join(elementos))   # muestro los elementos


    # Inserciones
    # argumentos: dato (valor a insertar)

    # Inserto un nuevo nodo al principio de la lista
    def insertar_principio(self, dato):
        nuevo_nodo = Nodo(dato)             # creo un nuevo nodo con el dato
        nuevo_nodo.siguiente = self.cabeza  # el siguiente del nuevo nodo es el actual cabeza
        self.cabeza = nuevo_nodo            # actualizo la cabeza para que sea el nuevo nodo
        print(f"Elemento '{dato}' insertado al principio.")
    

    # Inserto un nuevo nodo al final de la lista
    def insertar_final(self, dato):
        nuevo_nodo = Nodo(dato)   # creo un nuevo nodo con el dato
        
        if self.esta_vacia():
            self.cabeza = nuevo_nodo  # si la lista está vacía, el nuevo nodo es la cabeza
        else: # si no está vacía, recorro hasta el final y agrego el nuevo nodo
            actual = self.cabeza            # comienzo desde la cabeza
            while actual.siguiente:         # mientras haya un siguiente nodo
                actual = actual.siguiente   # avanzo al siguiente nodo
            actual.siguiente = nuevo_nodo   # el siguiente del último nodo es el nuevo nodo
        print(f"Elemento '{dato}' insertado al final.")
    
    # Inserto un nuevo nodo después de un nodo con valor referencia
    # argumentos: dato (valor a insertar), referencia (valor del nodo después del cual insertar)
    # Inserta un nuevo nodo después de un nodo con valor de referencia
    def insertar_despues_de(self, dato, referencia):
        if self.esta_vacia():
            print("La lista está vacía.")
            return False
        
        actual = self.cabeza                # comienzo desde la cabeza
        while actual:                       # recorro mientras haya nodo
            if actual.dato == referencia:  # encontré el nodo referencia
                nuevo_nodo = Nodo(dato)  
                # el nuevo nodo apunta al siguiente del nodo referencia
                nuevo_nodo.siguiente = actual.siguiente
                # el nodo referencia ahora apunta al nuevo nodo
                actual.siguiente = nuevo_nodo
                print(f"Elemento '{dato}' insertado después de '{referencia}'.")
                return True
            actual = actual.siguiente  # sigo avanzando
        
        print(f"Elemento '{referencia}' no encontrado.")
        return False


    # Inserta un nuevo nodo antes de un nodo con valor de referencia
    def insertar_antes_de(self, dato, referencia):
        if self.esta_vacia():
            print("La lista está vacía.")
            return False
        
        if self.cabeza.dato == referencia:  # si la referencia es la cabeza
            self.insertar_principio(dato)   # inserto al principio
            return True
        
        # Recorro buscando el nodo anterior al de la referencia
        actual = self.cabeza
        while actual.siguiente:                      # mientras haya un siguiente nodo
            if actual.siguiente.dato == referencia:  # si el siguiente es la referencia
                nuevo_nodo = Nodo(dato)
                # el nuevo nodo apunta al nodo referencia
                nuevo_nodo.siguiente = actual.siguiente
                # el nodo anterior apunta al nuevo nodo
                actual.siguiente = nuevo_nodo
                print(f"Elemento '{dato}' insertado antes de '{referencia}'.")
                return True
            actual = actual.siguiente
        
        print(f"Elemento '{referencia}' no encontrado.")
        return False


    # Inserto un nuevo nodo en una posición específica (1, 2, 3...)
    # argumentos: dato (valor a insertar), posicion (posición donde insertar, 1 es el primer lugar)
    def insertar_posicion(self, dato, posicion):
        if posicion < 1:
            print("La posición debe ser mayor a 0.")
            return False
        
        if posicion == 1:  # si hay que insertar al principio
            self.insertar_principio(dato)
            return True
        
        nuevo_nodo = Nodo(dato)
        actual = self.cabeza  # comienzo desde la cabeza
        
        # avanzo hasta el nodo anterior a la posición deseada
        for i in range(posicion - 2):
            if actual is None:  # si me quedo sin nodos antes de llegar, la posición no existe
                print(f"La posición {posicion} está fuera del rango de la lista.")
                return False
            actual = actual.siguiente
        
        if actual is None:  # caso si la lista es más corta que la posición
            print(f"La posición {posicion} está fuera del rango de la lista.")
            return False
        
        # inserto el nuevo nodo en la posición
        nuevo_nodo.siguiente = actual.siguiente  # el nuevo nodo apunta al que estaba en esa posición
        actual.siguiente = nuevo_nodo            # el nodo anterior apunta ahora al nuevo
        print(f"Elemento '{dato}' insertado en la posición {posicion}.")
        return True



    # contar elementos
    def contar_elementos(self):
        contador = 0
        actual = self.cabeza            # comienzo desde la cabeza
        while actual:                   # mientras haya un nodo actual
            contador += 1               # incremento el contador
            actual = actual.siguiente   # avanzo al siguiente nodo
        return contador                 # devuelvo la cantidad de elementos contados
    
    # buscar elemento
    # argumentos: dato (valor a buscar)
    def buscar_elemento(self, dato):
        posicion = 1          # la posición comienza en 1
        actual = self.cabeza  # comienzo desde la cabeza
        
        while actual:                 # mientras haya un nodo actual
            if actual.dato == dato:   # si encuentro el dato
                print(f"Elemento '{dato}' encontrado en la posición {posicion}.")   
                return posicion         # retorno la posición donde lo encontré
            actual = actual.siguiente   # si no, avanzo al siguiente nodo
            posicion += 1               # incremento la posición
        
        print(f"Elemento '{dato}' no encontrado.")  # si no encontré el dato
        return -1                                   # retorno -1 para indicar que no lo encontré
    
    # eliminar elementos

    # eliminar el primer nodo de la lista
    def eliminar_principio(self):
        if self.esta_vacia():
            print("La lista está vacía.")
            return None
        
        dato_eliminado = self.cabeza.dato     # guardo el dato del nodo que voy a eliminar
        self.cabeza = self.cabeza.siguiente   # actualizo la cabeza para que apunte al siguiente nodo
        print(f"Elemento '{dato_eliminado}' eliminado del principio.")  #muestro el dato eliminado
        return dato_eliminado
    
    # eliminar el último nodo de la lista
    def eliminar_final(self):
        if self.esta_vacia():
            print("La lista está vacía.")
            return None
        
        # Si el único nodo es la cabeza
        if self.cabeza.siguiente is None:
            dato_eliminado = self.cabeza.dato # guardo el dato del nodo que voy a eliminar
            self.cabeza = None # la lista queda vacía
            print(f"Elemento '{dato_eliminado}' eliminado del final.")  # muestro el dato eliminado
            return dato_eliminado
        
        # si no, recorro hasta el penúltimo nodo
        actual = self.cabeza               # comienzo desde la cabeza
        while actual.siguiente.siguiente:  # mientras el siguiente del siguiente no sea None
            actual = actual.siguiente      # avanzo al siguiente nodo hasta llegar penúltimo
        
        dato_eliminado = actual.siguiente.dato  # guardo el dato del último nodo
        actual.siguiente = None                 # el siguiente del penúltimo nodo es None, eliminando el último nodo
        print(f"Elemento '{dato_eliminado}' eliminado del final.")
        return dato_eliminado
    
    # eliminar un nodo por su valor
    # argumentos: dato (valor a eliminar)

    def eliminar_por_valor(self, dato):
        if self.esta_vacia():
            print("La lista está vacía.")
            return False
        
        # Si el elemento a eliminar es el primero
        if self.cabeza.dato == dato:
            self.eliminar_principio() # reutilizo el método para eliminar el primer nodo
            return True
        
        # si no, recorro la lista buscando el nodo con el dato
        actual = self.cabeza                    # comienzo desde la cabeza
        while actual.siguiente:                 # mientras haya un siguiente nodo
            if actual.siguiente.dato == dato:   # si el siguiente nodo es el nodo a eliminar
                actual.siguiente = actual.siguiente.siguiente # salteo el nodo a eliminar, conectando con su siguiente
                print(f"Elemento '{dato}' eliminado.")
                return True
            
            # si no, avanzo al siguiente nodo hasta encontrarlo o llegar al final
            actual = actual.siguiente
        
        print(f"Elemento '{dato}' no encontrado.") # si no encontré el dato 
        return False

def menu_lista_enlazada():
    lista = ListaEnlazada()
    
    while True:
        print("\n" + "="*50)
        print("           LISTA ENLAZADA - MENÚ PRINCIPAL")
        print("="*50)
        print("1.  Crear lista")
        print("2.  Mostrar lista")
        print("3.  Insertar al principio")
        print("4.  Insertar al final")
        print("5.  Insertar después de elemento")
        print("6.  Insertar antes de elemento")
        print("7.  Insertar en posición específica")
        print("8.  Contar elementos")
        print("9.  Buscar elemento")
        print("10. Eliminar del principio")
        print("11. Eliminar del final")
        print("12. Eliminar por valor")
        print("0.  Salir")
        print("="*50)
        
        try:
            opcion = int(input("Seleccione una opción: "))
            
            if opcion == 0:
                print("Programa terminado.")
                break
            elif opcion == 1:
                lista.crear_lista()
            elif opcion == 2:
                lista.mostrar_lista()
            elif opcion == 3:
                dato = input("Ingrese el elemento a insertar: ")
                lista.insertar_principio(dato)
            elif opcion == 4:
                dato = input("Ingrese el elemento a insertar: ")
                lista.insertar_final(dato)
            elif opcion == 5:
                dato = input("Ingrese el elemento a insertar: ")
                referencia = input("Ingrese el elemento después del cual insertar: ")
                lista.insertar_despues_de(dato, referencia)
            elif opcion == 6:
                dato = input("Ingrese el elemento a insertar: ")
                referencia = input("Ingrese el elemento antes del cual insertar: ")
                lista.insertar_antes_de(dato, referencia)
            elif opcion == 7:
                dato = input("Ingrese el elemento a insertar: ")
                posicion = int(input("Ingrese la posición (1, 2, 3...): "))
                lista.insertar_posicion(dato, posicion)
            elif opcion == 8:
                cantidad = lista.contar_elementos()
                print(f"La lista tiene {cantidad} elementos.")
            elif opcion == 9:
                dato = input("Ingrese el elemento a buscar: ")
                lista.buscar_elemento(dato)
            elif opcion == 10:
                lista.eliminar_principio()
            elif opcion == 11:
                lista.eliminar_final()
            elif opcion == 12:
                dato = input("Ingrese el elemento a eliminar: ")
                lista.eliminar_por_valor(dato)
            else:
                print("Opción no válida. Intente nuevamente.")
            
            # 👇 Pausa antes de volver al menú
            input("\nPresione ENTER para continuar")

        except ValueError:
            print("Error: Debe ingresar un número válido.")
        except KeyboardInterrupt:
            print("\n\nPrograma terminado")
            break


# Ejecutar el programa
if __name__ == "__main__":
    print("LISTA ENLAZADA")
    menu_lista_enlazada()

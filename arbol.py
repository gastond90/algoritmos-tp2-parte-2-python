# Constructor de NodoArbol.
# Argumentos:
#   dato (int): valor que contendrá el nodo.
# Cada nodo tiene un dato, un hijo izquierdo y un hijo derecho.
class NodoArbol:
    def __init__(self, dato):
        self.dato = dato
        self.izquierdo = None
        self.derecho = None

# Constructor de ArbolBinarioBusqueda.
# Contiene la raíz del árbol y los métodos principales.
class ArbolBinarioBusqueda:
    
    def __init__(self):
        self.raiz = None  # Al inicio el árbol está vacío
    
    def esta_vacio(self):
        # Retorno True si el árbol no tiene raíz
        return self.raiz is None
    
    # CREAR ÁRBOL
    # Solicita al usuario una cantidad y valores enteros para construir el árbol.
    def crear_arbol(self):
        print("\n--- CREAR ÁRBOL BINARIO ---")
        try:
            cantidad = int(input("¿Cuántos elementos desea agregar al árbol?: "))
            
            for i in range(cantidad):
                while True:
                    try:
                        elemento = int(input(f"Ingrese el elemento {i+1} (número entero): "))
                        self.agregar_elemento(elemento)  # Inserto cada número en el árbol
                        break
                    except ValueError:
                        print("Error: Debe ingresar un número entero válido.")
            
            print(f"\nÁrbol creado exitosamente con {cantidad} elementos.")
            
        except ValueError:
            print("Error: Debe ingresar un número válido para la cantidad.")


    # AGREGAR ELEMENTO
    # Inserta un nuevo nodo en el árbol de forma ordenada
    # Argumentos:
    #   dato (int): valor a insertar en la posición correspondiente.
    def agregar_elemento(self, dato):
        if self.raiz is None:
            # Si no hay raíz, el nuevo elemento se convierte en la raíz
            self.raiz = NodoArbol(dato)
            print(f"Elemento '{dato}' agregado como raíz del árbol.")
        else:
            # Si ya hay raíz, lo inserto recursivamente en la posición correcta
            if self._agregar_recursivo(self.raiz, dato):
                print(f"Elemento '{dato}' agregado al árbol.")

    # AGREGAR RECURSIVO
    # Inserta un valor en el árbol de forma recursiva.
    # Argumentos:
    #   nodo (NodoArbol): nodo actual en el que se evalúa la inserción.
    #   dato (int): valor a insertar.
    # Retorna:
    #   bool: True si se insertó el dato, False si el dato ya existía.          
    
    def _agregar_recursivo(self, nodo, dato):
        # Comparo el valor y lo coloco en el subárbol izquierdo o derecho
        if dato < nodo.dato:
            # si el dato es menor, voy al subárbol izquierdo y lo inserto ahí
            if nodo.izquierdo is None:
                nodo.izquierdo = NodoArbol(dato)
                return True
            else:
              # si no, sigo bajando por el subárbol izquierdo recursivamente 
                return self._agregar_recursivo(nodo.izquierdo, dato)
            
        elif dato > nodo.dato:
            # si el dato es mayor, voy al subárbol derecho y lo inserto ahí
            if nodo.derecho is None:
                nodo.derecho = NodoArbol(dato)
                return True
            else:
            # si no, sigo bajando por el subárbol derecho recursivamente
                return self._agregar_recursivo(nodo.derecho, dato)
        else:
            # Si el valor ya existe, no lo inserto
            print(f"El elemento '{dato}' ya existe en el árbol.")
            return False
    
    #BUSCAR ELEMENTO
    # Argumentos:
    #   dato (int): valor a buscar.
    # Retorna:
    #   bool: True si el valor existe, False en caso contrario.

    def buscar_elemento(self, dato):
      # Si está vacío, devuelvo False
        if self.esta_vacio():
            print("El árbol está vacío.")
            return False
        
    # Si no, busco recursivamente el valor en el árbol y retorno el resultado
        encontrado = self._buscar_recursivo(self.raiz, dato)
        if encontrado:
            print(f"Elemento '{dato}' encontrado en el árbol.")
        else:
            print(f"Elemento '{dato}' no encontrado en el árbol.")
        return encontrado
    
    # Buscar un valor en el árbol de forma recursiva.
    # Argumentos:
    #   nodo (NodoArbol): nodo actual a evaluar.
    #   dato (int): valor a buscar.
    # Retorna:
    #   bool: True si se encuentra, False si se llega a un nodo nulo.

    def _buscar_recursivo(self, nodo, dato):
        # Si llego a un nodo nulo, significa que el dato no está en el árbol
        if nodo is None:
            return False
        
        if dato == nodo.dato: # si el dato coincide con el nodo actual, lo encontré
            return True
        # si no, sigo buscando en el subárbol izquierdo o derecho según corresponda
        elif dato < nodo.dato:
            return self._buscar_recursivo(nodo.izquierdo, dato)
        else:
            return self._buscar_recursivo(nodo.derecho, dato)
        
    #RECORRIDOS
    # Inorden:
    # Muestra los valores del árbol en orden ascendente (Izq - Raíz - Der).
    def recorrido_inorden(self):
        print("\n--- RECORRIDO INORDEN ---")
        if self.esta_vacio():
            print("El árbol está vacío.")
            return
        
       # si no está vacío, recorro el árbol en inorden y muestro los elementos
        elementos = []
        self._inorden_recursivo(self.raiz, elementos)
        print("Inorden (Izq-Raíz-Der):", " -> ".join(map(str, elementos)))
        print("Este recorrido muestra los elementos en orden ascendente.")

    # Recorro el árbol en inorden de forma recursiva.
    # Argumentos:
    #   nodo (NodoArbol): nodo actual.
    #   elementos (list): lista acumuladora con los valores en orden.  
    
    def _inorden_recursivo(self, nodo, elementos):
        if nodo: # si el nodo no es nulo, sigo recorriendo
            self._inorden_recursivo(nodo.izquierdo, elementos) # primero voy al hijo izquierdo
            elementos.append(nodo.dato) # luego proceso el nodo actual
            self._inorden_recursivo(nodo.derecho, elementos)  # finalmente voy al hijo derecho
    
    # Preorden: 
    # Muestra los valores del árbol en orden (Raíz - Izq - Der).
    def recorrido_preorden(self):
        print("\n--- RECORRIDO PREORDEN ---")
        if self.esta_vacio():
            print("El árbol está vacío.")
            return
        
      # si no está vacío, recorro el árbol en preorden y muestro los elementos
        elementos = []
        self._preorden_recursivo(self.raiz, elementos)
        print("Preorden (Raíz-Izq-Der):", " -> ".join(map(str, elementos)))
        print("Este recorrido muestra primero la raíz, luego subárboles.")

    # Recorro el árbol en preorden de forma recursiva.
    # Argumentos:
    #   nodo (NodoArbol): nodo actual.
    #   elementos (list): lista acumuladora con los valores en orden. 
    
    def _preorden_recursivo(self, nodo, elementos):
        if nodo: # si el nodo no es nulo, sigo recorriendo
            elementos.append(nodo.dato) # primero proceso el nodo actual
            self._preorden_recursivo(nodo.izquierdo, elementos) # luego voy al hijo izquierdo
            self._preorden_recursivo(nodo.derecho, elementos) # finalmente voy al hijo derecho

    # Postorden:
    # Muestra los valores del árbol en orden (Izq - Der - Raíz).
    def recorrido_postorden(self):
        print("\n--- RECORRIDO POSTORDEN ---")
        if self.esta_vacio():
            print("El árbol está vacío.")
            return
        
        elementos = []
        self._postorden_recursivo(self.raiz, elementos)
        print("Postorden (Izq-Der-Raíz):", " -> ".join(map(str, elementos)))
        print("Este recorrido procesa hojas antes que nodos internos.")

    # Recorro el árbol en postorden de forma recursiva.
    # Argumentos:
    #   nodo (NodoArbol): nodo actual.
    #   elementos (list): lista acumuladora con los valores en orden.
   
    def _postorden_recursivo(self, nodo, elementos):
        if nodo: # si el nodo no es nulo, sigo recorriendo
            self._postorden_recursivo(nodo.izquierdo, elementos)  # primero voy al hijo izquierdo
            self._postorden_recursivo(nodo.derecho, elementos)  # luego voy al hijo derecho
            elementos.append(nodo.dato)   # finalmente proceso el nodo actual

    #MOSTRAR TODOS LOS RECORRIDOS
    def mostrar_todos_recorridos(self):
        if self.esta_vacio():
            print("El árbol está vacío.")
            return
        
        print("\n" + "="*60)
        print("              TODOS LOS RECORRIDOS")
        print("="*60)
        
        # Inorden
        elementos_in = []
        self._inorden_recursivo(self.raiz, elementos_in)
        print("INORDEN   (Izq-Raíz-Der): ", " -> ".join(map(str, elementos_in)))
        
        # Preorden
        elementos_pre = []
        self._preorden_recursivo(self.raiz, elementos_pre)
        print("PREORDEN  (Raíz-Izq-Der): ", " -> ".join(map(str, elementos_pre)))
        
        # Postorden
        elementos_post = []
        self._postorden_recursivo(self.raiz, elementos_post)
        print("POSTORDEN (Izq-Der-Raíz): ", " -> ".join(map(str, elementos_post)))
        
        print("="*60)


#MENÚ PRINCIPAL
def menu_arbol_binario():
    arbol = ArbolBinarioBusqueda()
    
    while True:
        print("\n" + "="*60)
        print("           ÁRBOL BINARIO DE BÚSQUEDA - MENÚ PRINCIPAL")
        print("="*60)
        print("1. Crear árbol completo")
        print("2. Agregar un elemento")
        print("3. Buscar elemento")
        print("4. Mostrar recorrido INORDEN")
        print("5. Mostrar recorrido PREORDEN")
        print("6. Mostrar recorrido POSTORDEN")
        print("7. Mostrar todos los recorridos")
        print("0. Salir")
        print("="*60)
        
        try:
            opcion = int(input("Seleccione una opción: "))
            
            if opcion == 0:
                print("Programa terminado.")
                break
            elif opcion == 1:
                # Si ya había un árbol, se reemplaza por uno nuevo
                arbol = ArbolBinarioBusqueda()
                arbol.crear_arbol()
            elif opcion == 2:
                try:
                    dato = int(input("Ingrese el elemento a agregar (número): "))
                    arbol.agregar_elemento(dato)
                except ValueError:
                    print("Error: Debe ingresar un número entero válido.")
            elif opcion == 3:
                if arbol.esta_vacio():
                    print("El árbol está vacío. Primero agregue algunos elementos.")
                else:
                    try:
                        dato = int(input("Ingrese el elemento a buscar: "))
                        arbol.buscar_elemento(dato)
                    except ValueError:
                        print("Error: Debe ingresar un número entero válido.")
            elif opcion == 4:
                arbol.recorrido_inorden()
            elif opcion == 5:
                arbol.recorrido_preorden()
            elif opcion == 6:
                arbol.recorrido_postorden()
            elif opcion == 7:
                arbol.mostrar_todos_recorridos()
            else:
                print("Opción no válida. Intente nuevamente.")

            input("\nPresione ENTER para continuar")
        
        except ValueError:
            print("Error: Debe ingresar un número válido.")
        except KeyboardInterrupt:
            print("\n\nPrograma terminado")
            break


#EJECUCIÓN
if __name__ == "__main__":
    print("ÁRBOL BINARIO DE BÚSQUEDA")
    menu_arbol_binario()

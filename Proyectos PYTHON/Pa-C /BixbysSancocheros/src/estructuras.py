"""
Estructuras de datos y algoritmos vistos en clase (SIC 2026, capítulos 4, 5 y 6),
aplicados al análisis de rendimiento académico.

- ColaAlertas      -> COLA (FIFO) de estudiantes en riesgo para atenderlos en orden.
- PilaHistorial    -> PILA (LIFO) con las últimas consultas hechas en el menú.
- TablaHash        -> TABLA HASH para buscar estudiantes por su ID en O(1) promedio.
- quick_sort       -> ORDENAMIENTO RÁPIDO para el ranking de riesgo.
- merge_sort       -> ORDENAMIENTO POR FUSIÓN (estable) para ordenar por promedio.
- busqueda_binaria -> BÚSQUEDA BINARIA sobre una lista ordenada de IDs.
"""
from collections import deque


class ColaAlertas:
    """Cola FIFO: el primer estudiante en entrar es el primero en ser atendido."""

    def __init__(self):
        self._items = deque()

    def encolar(self, estudiante):
        self._items.append(estudiante)

    def desencolar(self):
        if self.esta_vacia():
            return None
        return self._items.popleft()

    def ver_frente(self):
        return None if self.esta_vacia() else self._items[0]

    def esta_vacia(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

    def __str__(self):
        return f"ColaAlertas({len(self)} estudiantes pendientes)"


class PilaHistorial:
    """Pila LIFO con las últimas acciones del usuario."""

    def __init__(self, limite=10):
        self._items = []
        self._limite = limite

    def push(self, accion):
        self._items.append(accion)
        if len(self._items) > self._limite:
            self._items.pop(0)

    def pop(self):
        return self._items.pop() if self._items else None

    def peek(self):
        return self._items[-1] if self._items else None

    def listar(self):
        """Devuelve las acciones de la más reciente a la más antigua."""
        return self._items[::-1]

    def __len__(self):
        return len(self._items)


class TablaHash:
    """Tabla hash con encadenamiento (listas) para resolver colisiones."""

    def __init__(self, capacidad=1024):
        self._capacidad = capacidad
        self._tabla = [[] for _ in range(capacidad)]
        self._tamano = 0

    def _hash(self, clave):
        # Función hash propia: suma ponderada de los caracteres de la clave.
        h = 0
        for caracter in str(clave):
            h = (h * 31 + ord(caracter)) % self._capacidad
        return h

    def put(self, clave, valor):
        cubeta = self._tabla[self._hash(clave)]
        for i, (k, _) in enumerate(cubeta):
            if k == clave:
                cubeta[i] = (clave, valor)
                return
        cubeta.append((clave, valor))
        self._tamano += 1

    def get(self, clave):
        for k, v in self._tabla[self._hash(clave)]:
            if k == clave:
                return v
        return None

    def __contains__(self, clave):
        return self.get(clave) is not None

    def __len__(self):
        return self._tamano


def quick_sort(lista, clave=lambda x: x, descendente=False):
    """Quick Sort recursivo (pivote al inicio), como en el capítulo 5."""
    if len(lista) <= 1:
        return list(lista)
    vp = clave(lista[0])
    # Partición en tres grupos: así los valores repetidos no hacen crecer la recursión.
    iguales = [x for x in lista if clave(x) == vp]
    if descendente:
        menores = [x for x in lista if clave(x) > vp]
        mayores = [x for x in lista if clave(x) < vp]
    else:
        menores = [x for x in lista if clave(x) < vp]
        mayores = [x for x in lista if clave(x) > vp]
    return quick_sort(menores, clave, descendente) + iguales + quick_sort(mayores, clave, descendente)


def merge_sort(lista, clave=lambda x: x):
    """Merge Sort (divide y vencerás). Es estable: respeta el orden de empates."""
    if len(lista) <= 1:
        return list(lista)
    mitad = len(lista) // 2
    izquierda = merge_sort(lista[:mitad], clave)
    derecha = merge_sort(lista[mitad:], clave)
    resultado, i, j = [], 0, 0
    while i < len(izquierda) and j < len(derecha):
        if clave(izquierda[i]) <= clave(derecha[j]):
            resultado.append(izquierda[i]); i += 1
        else:
            resultado.append(derecha[j]); j += 1
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado


def busqueda_binaria(lista_ordenada, objetivo):
    """Devuelve el índice de 'objetivo' en una lista ordenada, o -1 si no está."""
    bajo, alto = 0, len(lista_ordenada) - 1
    while bajo <= alto:
        medio = (bajo + alto) // 2
        if lista_ordenada[medio] == objetivo:
            return medio
        if lista_ordenada[medio] < objetivo:
            bajo = medio + 1
        else:
            alto = medio - 1
    return -1

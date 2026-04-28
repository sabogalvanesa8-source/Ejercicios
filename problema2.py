import heapq

class Nodo:
    def __init__(self, frecuencia, simbolo=None, izq=None, der=None):
        self.frecuencia = frecuencia
        self.simbolo = simbolo
        self.izq = izq
        self.der = der

    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia


def construir_huffman(frecuencias):
    heap = []

    for simbolo, frecuencia in frecuencias.items():
        heapq.heappush(heap, Nodo(frecuencia, simbolo))

    while len(heap) > 1:
        n1 = heapq.heappop(heap)
        n2 = heapq.heappop(heap)

        nuevo = Nodo(n1.frecuencia + n2.frecuencia, None, n1, n2)
        heapq.heappush(heap, nuevo)

    return heap[0]


def generar_codigos(nodo, prefijo="", codigos=None):
    if codigos is None:
        codigos = {}

    if nodo.simbolo is not None:
        codigos[nodo.simbolo] = prefijo
    else:
        generar_codigos(nodo.izq, prefijo + "0", codigos)
        generar_codigos(nodo.der, prefijo + "1", codigos)

    return codigos


# PRUEBA
frecuencias = {
    "ERROR": 45,
    "INFO": 120,
    "WARN": 30,
    "DEBUG": 80,
    "TRACE": 15
}

raiz = construir_huffman(frecuencias)
codigos = generar_codigos(raiz)

print("Códigos Huffman:")
for k, v in codigos.items():
    print(k, ":", v)
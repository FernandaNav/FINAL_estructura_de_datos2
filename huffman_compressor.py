from collections import Counter
import heapq

class NodoHuffman:
    
    def __init__(self, caracter, frecuencia):
        self.caracter = caracter
        self.frecuencia = frecuencia
        self.izquierda = None
        self.derecha = None
    
    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia


class CompresorHuffman:
    
    def __init__(self):
        self.codigos = {}
        self.arbol = None
    
    def construir_arbol(self, mensaje):
        if not mensaje:
            return None
        
        frecuencias = Counter(mensaje)
        
        ##crear cola de prioridad (heap)
        heap = []
        for caracter, frecuencia in frecuencias.items():
            nodo = NodoHuffman(caracter, frecuencia)
            heapq.heappush(heap, nodo)
        
        while len(heap) > 1:
            izq = heapq.heappop(heap)
            der = heapq.heappop(heap)
            
            padre = NodoHuffman(None, izq.frecuencia + der.frecuencia)
            padre.izquierda = izq
            padre.derecha = der
            
            heapq.heappush(heap, padre)
        
        self.arbol = heap[0] if heap else None
        return self.arbol
    
    def generar_codigos(self, nodo=None, codigo=""):
        if nodo is None:
            nodo = self.arbol
        
        if nodo is None:
            return
        
        if nodo.caracter is not None:
            self.codigos[nodo.caracter] = codigo if codigo else "0"
            return
        
        ##recorrido recurcivo
        self.generar_codigos(nodo.izquierda, codigo + "0")
        self.generar_codigos(nodo.derecha, codigo + "1")
    
    def comprimir(self, mensaje):
        if not mensaje:
            return "", {}
        
        self.construir_arbol(mensaje)
        self.generar_codigos()
        
        mensaje_comprimido = ""
        for caracter in mensaje:
            mensaje_comprimido += self.codigos[caracter]
        
        return mensaje_comprimido, self.codigos
    
    def descomprimir(self, mensaje_comprimido, codigos):
        if not mensaje_comprimido or not codigos:
            return ""
        
        ##invertir diccionario de códigos
        codigos_inversos = {v: k for k, v in codigos.items()}
        
        mensaje_original = ""
        codigo_actual = ""
        
        for bit in mensaje_comprimido:
            codigo_actual += bit
            if codigo_actual in codigos_inversos:
                mensaje_original += codigos_inversos[codigo_actual]
                codigo_actual = ""
        
        return mensaje_original
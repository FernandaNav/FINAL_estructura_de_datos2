class FNV1Hash:
    ##mplementación del algoritmo de hash fnv-1
    
    def __init__(self):
        ##constantes
        self.FNV_prime = 16777619
        self.offset_basis = 2166136261
    
    def calcular_hash(self, mensaje):
        """Calcula el hash FNV-1 de un mensaje"""
        hash_value = self.offset_basis
        
        ##convertir a bytes si es string
        if isinstance(mensaje, str):
            mensaje = mensaje.encode('utf-8')
        
        for byte in mensaje:
            hash_value = hash_value * self.FNV_prime
            ##xor con el byte
            hash_value = hash_value ^ byte
            ##mantenerlo en 32 bits
            hash_value = hash_value & 0xffffffff
        
        return hash_value
import rsa
from fnv1_hash import FNV1Hash
from huffman_compressor import CompresorHuffman
from colors import Colors


class SistemaMensajeriaSegura:
    ##sistena principal
    
    def __init__(self):
        self.fnv_hash = FNV1Hash()
        self.compresor = CompresorHuffman()
        
        ##claves RSA
        self.clave_publica = None
        self.clave_privada = None
        
        ##datos del mensaje ingresado
        self.mensaje_original = ""
        self.hash_original = 0
        self.mensaje_comprimido = ""
        self.codigos_huffman = {}
        self.firma_digital = None
        
        ##simulacion
        self.paquete_enviado = {
            'mensaje_comprimido': None,
            'firma': None,
            'clave_publica': None,
            'codigos_huffman': None
        }
    
    def opcion_1_ingresar_mensaje(self):
        print(f"\n{Colors.magenta('OPCIÓN 1: INGRESAR MENSAJE')}")
        print("=" * 60)
        
        self.mensaje_original = input(f"\n{Colors.cyan('Ingrese el mensaje: ')}")
        
        if not self.mensaje_original:
            print(Colors.red("Error: El mensaje no puede estar vacío"))
            return
        
        print(f"\n{Colors.green('Mensaje ingresado correctamente')}")
        print(f"Mensaje: '{self.mensaje_original}'")
        print(f"Longitud: {len(self.mensaje_original)} caracteres")
    
    def opcion_2_calcular_hash(self):
        print(f"\n{Colors.magenta('OPCIÓN 2: CALCULAR HASH FNV-1')}")
        print("=" * 60)
        
        if not self.mensaje_original:
            print(Colors.red("Error: Primero debe ingresar un mensaje (Opción 1)"))
            return
        
        self.hash_original = self.fnv_hash.calcular_hash(self.mensaje_original)
        
        print(f"\n{Colors.green('Hash FNV-1 calculado:')}")
        print(f"Mensaje: '{self.mensaje_original}'")
        print(f"{Colors.cyan('Hash (decimal):')} {self.hash_original}")
        print(f"{Colors.cyan('Hash (hexadecimal):')} 0x{self.hash_original:08X}")
        print(f"{Colors.cyan('Hash (binario):')} {bin(self.hash_original)}")
    
    def opcion_3_comprimir_mensaje(self):
        print(f"\n{Colors.magenta('OPCIÓN 3: COMPRIMIR MENSAJE (HUFFMAN)')}")
        print("=" * 60)
        
        if not self.mensaje_original:
            print(Colors.red("Error: Primero debe ingresar un mensaje (Opción 1)"))
            return
        
        
        self.mensaje_comprimido, self.codigos_huffman = self.compresor.comprimir(self.mensaje_original)
        
        tamano_original = len(self.mensaje_original) * 8  # bits (ASCII de 8 bits)
        tamano_comprimido = len(self.mensaje_comprimido)
        porcentaje_compresion = ((tamano_original - tamano_comprimido) / tamano_original) * 100
        
        print(f"\n{Colors.green('Mensaje comprimido exitosamente')}")
        print(f"Tamaño original: {tamano_original} bits ({len(self.mensaje_original)} caracteres)")
        print(f"Tamaño comprimido: {tamano_comprimido} bits")
        print(f"Reducción: {porcentaje_compresion:.2f}%")
        print(f"\n{Colors.cyan('Códigos Huffman generados:')}")
        for caracter, codigo in sorted(self.codigos_huffman.items()):
            print(f"  '{caracter}' → {codigo}")
        print(f"\n{Colors.cyan('Mensaje comprimido (primeros 100 bits):')}")
        print(f"  {self.mensaje_comprimido[:100]}{'...' if len(self.mensaje_comprimido) > 100 else ''}")
    
    def opcion_4_firmar_hash(self):
        print(f"\n{Colors.magenta('OPCIÓN 4: FIRMAR HASH CON CLAVE PRIVADA RSA')}")
        print("=" * 60)
        
        if not self.hash_original:
            print(Colors.red("Error: Primero debe calcular el hash (Opción 2)"))
            return
        
        # Generar claves RSA (512 bits)
        print(f"\n{Colors.cyan('Generando par de claves RSA (512 bits)...')}")
        self.clave_publica, self.clave_privada = rsa.newkeys(512)
        
        print(f"\n{Colors.green('Claves RSA generadas:')}")
        print(f"{Colors.cyan('Clave Pública:')}")
        print(f"  n = {self.clave_publica.n}")
        print(f"  e = {self.clave_publica.e}")
        print(f"\n{Colors.cyan('Clave Privada:')}")
        print(f"  n = {self.clave_privada.n}")
        print(f"  d = {self.clave_privada.d}")
        
        # Convertir hash a bytes para firmar
        hash_bytes = str(self.hash_original).encode('utf-8')
        
        # Firmar el hash con la clave privada usando SHA-256
        print(f"\n{Colors.cyan('Firmando el hash con la clave privada...')}")
        self.firma_digital = rsa.sign(hash_bytes, self.clave_privada, "SHA-256")
        
        print(f"\n{Colors.green('Hash firmado digitalmente:')}")
        print(f"Hash original: {self.hash_original}")
        print(f"Firma digital (hex): {self.firma_digital.hex()[:80]}...")
        print(f"Tamaño de firma: {len(self.firma_digital)} bytes")
        print(f"\n{Colors.yellow('IMPORTANTE: La clave privada NO debe transmitirse')}")
    
    def opcion_5_simular_envio(self):
        print(f"\n{Colors.magenta('OPCIÓN 5: SIMULAR ENVÍO')}")
        print("=" * 60)
        
        if not self.mensaje_comprimido or not self.firma_digital or not self.clave_publica:
            print(Colors.red("Error: Debe completar los pasos anteriores (1-4)"))
            return
        
        ##simular envío
        self.paquete_enviado['mensaje_comprimido'] = self.mensaje_comprimido
        self.paquete_enviado['firma'] = self.firma_digital
        self.paquete_enviado['clave_publica'] = self.clave_publica
        self.paquete_enviado['codigos_huffman'] = self.codigos_huffman
        
        print(f"\n{Colors.cyan('Simulando envío del paquete...')}")
        print(f"\n{Colors.green('Paquete preparado para envío:')}")
        print(f"Contenido del paquete (REMITENTE → RECEPTOR):")
        print(f"  • Mensaje comprimido: {len(self.paquete_enviado['mensaje_comprimido'])} bits")
        print(f"  • Firma digital: {len(self.paquete_enviado['firma'])} bytes")
        print(f"  • Clave pública: incluida")
        print(f"  • Códigos Huffman: {len(self.paquete_enviado['codigos_huffman'])} caracteres")
        print(f"\n{Colors.green('Paquete enviado exitosamente')}")
        print(f"{Colors.yellow('La clave privada permanece segura y NO se transmite')}")
        print(f"\nEl receptor podrá:")
        print(f"  • Descomprimir el mensaje")
        print(f"  • Verificar la firma con la clave pública")
        print(f"  • Confirmar la autenticidad del remitente")
    
    def opcion_6_verificar_firma(self):
        print(f"\n{Colors.magenta('OPCIÓN 6: DESCOMPRIMIR Y VERIFICAR FIRMA (RECEPTOR)')}")
        print("=" * 60)
        
        if not self.paquete_enviado['mensaje_comprimido']:
            print(Colors.red("Error: No hay mensaje enviado (debe ejecutar Opción 5)"))
            return
        
        print(f"\n{Colors.cyan('RECEPTOR: Recibiendo paquete...')}")
        
        # Paso 1: Descomprimir mensaje
        print(f"\n{Colors.cyan('Paso 1: Descomprimiendo mensaje...')}")
        mensaje_descomprimido = self.compresor.descomprimir(
            self.paquete_enviado['mensaje_comprimido'],
            self.paquete_enviado['codigos_huffman']
        )
        print(f"Mensaje descomprimido: '{mensaje_descomprimido}'")
        

        print(f"\n{Colors.cyan('Paso 2: Calculando hash FNV-1 del mensaje recibido...')}")
        hash_recibido = self.fnv_hash.calcular_hash(mensaje_descomprimido)
        print(f"Hash calculado: {hash_recibido}")
        print(f"Hash original enviado: {self.hash_original}")
        
        print(f"\n{Colors.cyan('Paso 3: Verificando firma digital con clave pública...')}")
        
        # Convertir hash recibido a bytes
        hash_recibido_bytes = str(hash_recibido).encode('utf-8')
        
        try:
            rsa.verify(hash_recibido_bytes, self.paquete_enviado['firma'], self.paquete_enviado['clave_publica'])
            
            print(f"\n{Colors.green('MENSAJE AUTÉNTICO Y NO MODIFICADO')}")
            print("=" * 60)
            print("✓ La firma es válida")
            print("✓ El mensaje proviene del remitente auténtico")
            print("✓ El mensaje NO ha sido alterado")
            print(f"✓ Hash original ({self.hash_original}) = Hash recibido ({hash_recibido})")
            print(f"\nMensaje verificado: '{mensaje_descomprimido}'")
            print("=" * 60)
            
        except rsa.VerificationError:
            print(f"\n{Colors.red('MENSAJE ALTERADO O FIRMA NO VÁLIDA')}")
            print("=" * 60)
            print("✗ La firma digital NO es válida")
            print("✗ El mensaje pudo haber sido alterado")
            print("✗ La autenticidad NO puede ser verificada")
            print(f"⚠ Hash original: {self.hash_original}")
            print(f"⚠ Hash recibido: {hash_recibido}")
            print("=" * 60)
    
    def opcion_7_mostrar_autenticidad(self):
        print(f"\n{Colors.magenta('OPCIÓN 7: MOSTRAR AUTENTICIDAD DEL MENSAJE')}")
        print("=" * 60)
        
        if not self.paquete_enviado['mensaje_comprimido']:
            print(Colors.red("Error: No hay verificación realizada (ejecute Opción 6)"))
            return
        
        print(f"\n{Colors.cyan('REPORTE COMPLETO DE VERIFICACIÓN:')}")
        print("-" * 60)
        
        mensaje_descomprimido = self.compresor.descomprimir(
            self.paquete_enviado['mensaje_comprimido'],
            self.paquete_enviado['codigos_huffman']
        )
        hash_recibido = self.fnv_hash.calcular_hash(mensaje_descomprimido)
        hash_recibido_bytes = str(hash_recibido).encode('utf-8')
        
        print(f"\n{Colors.cyan('VERIFICANDO MENSAJE ORIGINAL:')}")
        print(f"Mensaje original:    '{self.mensaje_original}'")
        print(f"Mensaje recibido:    '{mensaje_descomprimido}'")
        print(f"Hash original:       {self.hash_original}")
        print(f"Hash recibido:       {hash_recibido}")
        
        try:
            rsa.verify(hash_recibido_bytes, self.paquete_enviado['firma'], self.paquete_enviado['clave_publica'])
            print(f"\n{Colors.green('RESULTADO: MENSAJE AUTÉNTICO Y NO MODIFICADO')}")
            print("La firma es válida. El mensaje no fue alterado.")
        except rsa.VerificationError:
            print(f"\n{Colors.red('RESULTADO: FIRMA NO VÁLIDA')}")
            print("La firma no coincide con el mensaje.")
        
        print("\n" + "-" * 60)
        print(f"\n{Colors.cyan('SIMULANDO MENSAJE ALTERADO:')}")
        mensaje_alterado = mensaje_descomprimido + " [MODIFICADO]"
        hash_alterado = self.fnv_hash.calcular_hash(mensaje_alterado)
        hash_alterado_bytes = str(hash_alterado).encode('utf-8')
        
        print(f"Mensaje alterado:    '{mensaje_alterado}'")
        print(f"Hash alterado:       {hash_alterado}")
        
        try:
            rsa.verify(hash_alterado_bytes, self.paquete_enviado['firma'], self.paquete_enviado['clave_publica'])
            print(f"\n{Colors.green('Firma válida (esto NO debería pasar)')}")
        except rsa.VerificationError:
            print(f"\n{Colors.red('RESULTADO: FIRMA NO VÁLIDA')}")
            print("✓ La firma NO coincide con el mensaje alterado")
            print("✓ El sistema detectó la modificación correctamente")
            print("✓ La verificación funcionó como se esperaba")
        
        print("\n" + "=" * 60)
        print(Colors.cyan("CONCLUSIÓN:"))
        print("El sistema de firma digital funciona correctamente.")
        print("Cualquier alteración del mensaje es detectada.")
        print("=" * 60)
    
    def mostrar_menu(self):
        print(f"\n{Colors.magenta('SISTEMA DE MENSAJERÍA SEGURA')}")
        print("Hash FNV-1 | Compresión Huffman | Firma Digital RSA")
        print("=" * 60)
        print(f"\n{Colors.cyan('MENÚ DE OPCIONES:')}")
        print("1. Ingresar mensaje")
        print("2. Calcular hash FNV-1")
        print("3. Comprimir mensaje (Huffman)")
        print("4. Firmar el hash con la clave privada RSA")
        print("5. Simular envío (mensaje comprimido + firma + clave pública)")
        print("6. Descomprimir y verificar firma (clave pública)")
        print("7. Mostrar si el mensaje es auténtico o alterado")
        print("0. Salir")
        print("=" * 60)
    
    def ejecutar(self):
        print(f"\n{Colors.magenta('BIENVENIDO AL SISTEMA DE MENSAJERÍA SEGURA CON RSA')}")
        print("=" * 60)
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input(f"\n{Colors.cyan('Seleccione una opción: ')}").strip()
                
                if opcion == "1":
                    self.opcion_1_ingresar_mensaje()
                elif opcion == "2":
                    self.opcion_2_calcular_hash()
                elif opcion == "3":
                    self.opcion_3_comprimir_mensaje()
                elif opcion == "4":
                    self.opcion_4_firmar_hash()
                elif opcion == "5":
                    self.opcion_5_simular_envio()
                elif opcion == "6":
                    self.opcion_6_verificar_firma()
                elif opcion == "7":
                    self.opcion_7_mostrar_autenticidad()
                elif opcion == "0":
                    print(f"\n{Colors.green('Gracias por usar el Sistema de Mensajería Segura')}")
                    print("Sus datos han sido procesados de forma segura")
                    print("=" * 60)
                    break
                else:
                    print(Colors.red("Opción no válida. Por favor seleccione 0-7."))
                
                input(f"\n{Colors.cyan('Presione ENTER para continuar...')}")
                
            except KeyboardInterrupt:
                print(f"\n\n{Colors.yellow('Programa interrumpido por el usuario')}")
                break
            except Exception as e:
                print(Colors.red(f"Error inesperado: {e}"))
                input(f"\n{Colors.cyan('Presione ENTER para continuar...')}")
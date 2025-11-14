from sistema_mensajeria import SistemaMensajeriaSegura
from colors import Colors

if __name__ == "__main__":
    try:
        sistema = SistemaMensajeriaSegura()
        sistema.ejecutar()
    except ModuleNotFoundError:
        print(Colors.red("ERROR: La librería 'rsa' no está instalada"))
        print("Por favor instale con: pip install rsa") ##para que el programa funcione se debe instalar la librería rsa
        print("Luego ejecute el programa nuevamente")
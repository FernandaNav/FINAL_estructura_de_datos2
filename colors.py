class Colors:
    
    ##colores principales del programa
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    
    #estilos negrita y regresar a color original
    BOLD = '\033[1m'
    RESET = '\033[0m'
    
    @staticmethod
    def magenta(text):
        return f"{Colors.MAGENTA}{text}{Colors.RESET}"
    
    @staticmethod
    def cyan(text):
        return f"{Colors.CYAN}{text}{Colors.RESET}"
    
    @staticmethod
    def green(text):
        return f"{Colors.GREEN}{text}{Colors.RESET}"
    
    @staticmethod
    def red(text):
        return f"{Colors.RED}{text}{Colors.RESET}"
    
    @staticmethod
    def yellow(text):
        return f"{Colors.YELLOW}{text}{Colors.RESET}"
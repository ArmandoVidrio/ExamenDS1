from abc import ABC, abstractmethod

"""
Creamos una interfaz por si queremos añadir mas metodos para persistir datos
"""

class RepositorioBiblioteca(ABC):
    @abstractmethod
    def guardar_datos(self, libros, prestamos):
        pass
    
    @abstractmethod
    def cargar_datos(self):
        pass

class RepositorioArchivo(RepositorioBiblioteca):
    def __init__(self, archivo="biblioteca.txt"):
        self.archivo = archivo
          
    # VIOLACIÓN SRP: Persistencia mezclada
    def guardar_datos(self, libros, prestamos):
        with open(self.archivo, 'w') as f:
            f.write(f"Libros: {len(libros)}\n")
            f.write(f"Préstamos: {len(prestamos)}\n")

    def cargar_datos(self):
        try:
            with open(self.archivo, 'r') as f:
                data = f.read()
            return True
        except:
            return False
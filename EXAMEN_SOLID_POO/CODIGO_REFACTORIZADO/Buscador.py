from abc import ABC, abstractmethod

# Creamos clase abstracta
class Buscador(ABC):
    @abstractmethod
    def buscar_libro(self, libros, valor):
        pass
    
class BusquedaPorTitulo(Buscador):
    def buscar_libro(self, libros, valor):
        return [libro for libro in libros if valor.lower() in libro.titulo.lower()]


class BusquedaPorAutor(Buscador):
    def buscar_libro(self, libros, valor):
        return [libro for libro in libros if valor.lower() in libro.autor.lower()]
    
class BusquedaPorISBN(Buscador):
    def buscar_libro(self, libros, valor):
        return [libro for libro in libros if libro.isbn == valor]


class BusquedaPorDisponibilidad(Buscador):
    def buscar_libro(self, libros, valor):
        disponible = valor.lower() == "true"
        return [libro for libro in libros if libro.disponible == disponible]
from CODIGO_REFACTORIZADO.Buscador import Buscador
from CODIGO_REFACTORIZADO.Buscador import BusquedaPorTitulo
from CODIGO_REFACTORIZADO.ValidadorBiblioteca import ValidadorBiblioteca
from CODIGO_REFACTORIZADO.RepositorioBiblioteca import RepositorioArchivo
from CODIGO_REFACTORIZADO.ServicioNotificaciones import ServicioNotificaciones

"""
EXAMEN PRINCIPIOS SOLID - 2 HORAS
Sistema de Mini-Biblioteca

INSTRUCCIONES:
1. NO modifiques este archivo
2. Crea archivos nuevos para tus refactorizaciones
3. Asegúrate que el código siga funcionando

CÓDIGO BASE CON VIOLACIONES DELIBERADAS DE SOLID
"""

class Libro:
    def __init__(self, id, titulo, autor, isbn, disponible=True):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = disponible

class Prestamo:
    def __init__(self, id, libro_id, usuario, fecha):
        self.id = libro_id
        self.libro_id = libro_id
        self.usuario = usuario
        self.fecha = fecha
        self.devuelto = False

# VIOLACIÓN: Esta clase hace DEMASIADAS cosas (SRP)
# VIOLACIÓN: Búsqueda con if/elif (OCP)
# VIOLACIÓN: Dependencia directa de implementación (DIP)
class SistemaBiblioteca(Buscador):
    def __init__(self, validadorBiblioteca, repositorioArchivoTexto, servicioNotificaciones):
        # Inyec
        self.validadorBiblioteca = validadorBiblioteca
        self.repositorioArchivoTexto = repositorioArchivoTexto
        self.servicioNotificaciones = servicioNotificaciones
        self.libros = []
        self.prestamos = []
        self.contador_libro = 1
        self.contador_prestamo = 1
    
    # VIOLACIÓN SRP: Mezcla validación + lógica de negocio + persistencia
    def agregar_libro(self, titulo, autor, isbn):
        # Validación inline
        self.validadorBiblioteca.ValidarTitulo(titulo)
        self.validadorBiblioteca.ValidarAutor(autor)
        self.validadorBiblioteca.ValidarIsbn(isbn)
        
        # Lógica de negocio
        libro = Libro(self.contador_libro, titulo, autor, isbn)
        self.libros.append(libro)
        self.contador_libro += 1
        
        # Persistencia
        self.repositorioArchivoTexto.guardar_datos(self.libros, self.prestamos)
        
        return f"Libro '{titulo}' agregado exitosamente"
    
    # VIOLACIÓN OCP: Método cerrado a extensión
    def buscar_libro(self, estrategia, valor):
        # Dependiendo la estrategia que recibamos es como vamos a buscar el libro
        return estrategia.buscar_libro(self.libros, valor)
    
    # VIOLACIÓN SRP: Mezcla validación + lógica + persistencia
    def realizar_prestamo(self, libro_id, usuario):
        # Validación
        self.validadorBiblioteca.ValidarUsuario(usuario)
        
        # Buscar libro
        libro = None
        for l in self.libros:
            if l.id == libro_id:
                libro = l
                break
        
        if not libro:
            return "Error: Libro no encontrado"
        
        if not libro.disponible:
            return "Error: Libro no disponible"
        
        # Lógica de negocio
        from datetime import datetime
        prestamo = Prestamo(
            self.contador_prestamo,
            libro_id,
            usuario,
            datetime.now().strftime("%Y-%m-%d")
        )
        
        self.prestamos.append(prestamo)
        self.contador_prestamo += 1
        libro.disponible = False
        
        # Persistencia
        self.repositorioArchivoTexto.guardar_datos(self.libros, self.prestamos)
        
        # Notificación
        self.servicioNotificaciones.enviar_notificacion(usuario, libro.titulo)
        
        return f"Préstamo realizado a {usuario}"
    
    def devolver_libro(self, prestamo_id):
        prestamo = None
        for p in self.prestamos:
            if p.id == prestamo_id:
                prestamo = p
                break
        
        if not prestamo:
            return "Error: Préstamo no encontrado"
        
        if prestamo.devuelto:
            return "Error: Libro ya devuelto"
        
        for libro in self.libros:
            if libro.id == prestamo.libro_id:
                libro.disponible = True
                break
        
        prestamo.devuelto = True
        self.repositorioArchivoTexto.guardar_datos(self.libros, self.prestamos)
        
        return "Libro devuelto exitosamente"
    
    def obtener_todos_libros(self):
        return self.libros
    
    def obtener_libros_disponibles(self):
        return [libro for libro in self.libros if libro.disponible]
    
    def obtener_prestamos_activos(self):
        return [p for p in self.prestamos if not p.devuelto]


# VIOLACIÓN DIP: Dependencia directa de implementación
def main():
    # Creamos nuestra estrategia por la cual buscaremos el libro
    estrategia_buscar = BusquedaPorTitulo()
    # Creamos nuestro validador el cual sera utilizado por el sistema principal
    validadorBiblioteca = ValidadorBiblioteca()
    # Creamos nuestro repositorio para guardar informacion
    repositorioArchivoTexto = RepositorioArchivo()
    # Creamos nuestro servicio de notificaciones
    servicioNotificaciones = ServicioNotificaciones()
    # Creamos nuestro sistema principal
    sistema = SistemaBiblioteca(validadorBiblioteca, repositorioArchivoTexto, servicioNotificaciones)
    
    print("=== AGREGANDO LIBROS ===")
    print(sistema.agregar_libro("Cien Años de Soledad", "Gabriel García Márquez", "9780060883287"))
    print(sistema.agregar_libro("El Principito", "Antoine de Saint-Exupéry", "9780156012195"))
    print(sistema.agregar_libro("1984", "George Orwell", "9780451524935"))
    
    print("\n=== BÚSQUEDA POR AUTOR ===")
    # Pasamos la estrategia a utilizar
    resultados = sistema.buscar_libro(estrategia_buscar, "Garcia")
    for libro in resultados:
        print(f"- {libro.titulo} por {libro.autor}")
    
    print("\n=== REALIZAR PRÉSTAMO ===")
    print(sistema.realizar_prestamo(1, "Juan Pérez"))
    
    print("\n=== LIBROS DISPONIBLES ===")
    disponibles = sistema.obtener_libros_disponibles()
    for libro in disponibles:
        print(f"- {libro.titulo}")
    
    print("\n=== DEVOLVER LIBRO ===")
    print(sistema.devolver_libro(1))
    
    print("\n=== PRÉSTAMOS ACTIVOS ===")
    activos = sistema.obtener_prestamos_activos()
    print(f"Total de préstamos activos: {len(activos)}")


if __name__ == "__main__":
    main()

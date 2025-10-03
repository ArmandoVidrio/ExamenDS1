class ValidadorBiblioteca:
    def ValidarTitulo(self, titulo):
        if not titulo or len(titulo) < 2:
            return "Error: Título inválido"

    def ValidarAutor(self, autor):
        if not autor or len(autor) < 3:
            return "Error: Autor inválido"

    def ValidarIsbn(self, isbn):
        if not isbn or len(isbn) < 10:
                return "Error: ISBN inválido"
       
    def ValidarUsuario(self, usuario):
        if not usuario or len(usuario) < 3:
            return "Error: Nombre de usuario inválido"
#### Métodos Especiales (Dunder Methods)
class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    # Representación para desarrolladores
    def __repr__(self):
        return f"Libro('{self.titulo}', '{self.autor}', {self.paginas})"

    # Representación para usuarios
    def __str__(self):
        return f"'{self.titulo}' por {self.autor}"

    # Comparaciones
    def __eq__(self, otro):
        if isinstance(otro, Libro):
            return self.titulo == otro.titulo and self.autor == otro.autor
        return False

    def __lt__(self, otro):
        return self.paginas < otro.paginas

    # Longitud
    def __len__(self):
        return self.paginas

    # Hacer el objeto iterable (simulando páginas)
    def __iter__(self):
        return iter(range(1, self.paginas + 1))
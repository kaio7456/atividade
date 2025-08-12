# Classe Livro
class Livro:
    def __init__(self, titulo, autores, editora):
        self.titulo = titulo
        self.autores = autores
        self.editora = editora

    def display_details(self):
        print(f"Título: {self.titulo}")
        print(f"Autor(es): {self.autores}")
        print(f"Editora: {self.editora}")

# Classe Revista
class Revista:
    def __init__(self, titulo, autores, editora):
        self.titulo = titulo
        self.autores = autores
        self.editora = editora

    def display_details(self):
        print(f"Título: {self.titulo}")
        print(f"Autor(es): {self.autores}")
        print(f"Editora: {self.editora}")

# Classe Jornal
class Jornal:
    def __init__(self, titulo, autores, editora):
        self.titulo = titulo
        self.autores = autores
        self.editora = editora

    def display_details(self):
        print(f"Título: {self.titulo}")
        print(f"Autor(es): {self.autores}")
        print(f"Editora: {self.editora}")
# Criando objetos
livro1 = Livro("biblia", "Mateus", "joao")
revista1 = Revista("oruam", "dezed", "orochi")
jornal1 = Jornal("trafico", "g1", "globo")

# Exibindo os detalhes
livro1.display_details()
print("\n")
revista1.display_details()
print("\n")
jornal1.display_details()

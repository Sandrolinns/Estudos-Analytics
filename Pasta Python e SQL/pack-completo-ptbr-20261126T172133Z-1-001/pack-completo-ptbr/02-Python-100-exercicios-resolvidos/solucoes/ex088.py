class LivroIndisponivel(Exception):
    pass

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.emprestado_a = None

    def emprestar(self, socio):
        if self.emprestado_a is not None:
            raise LivroIndisponivel(f"'{self.titulo}' já está com {self.emprestado_a}")
        self.emprestado_a = socio

    def devolver(self):
        if self.emprestado_a is None:
            raise LivroIndisponivel(f"'{self.titulo}' não estava emprestado")
        self.emprestado_a = None

    def __str__(self):
        estado = "disponível" if self.emprestado_a is None else f"emprestado a {self.emprestado_a}"
        return f"{self.titulo} ({self.autor}) - {estado}"

class Biblioteca:
    def __init__(self):
        self.livros = []

    def adicionar(self, livro):
        self.livros.append(livro)

    def buscar(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                return livro
        raise KeyError(titulo)

    def disponiveis(self):
        return [livro for livro in self.livros if livro.emprestado_a is None]

biblioteca = Biblioteca()
biblioteca.adicionar(Livro("Dom Casmurro", "Machado de Assis"))
biblioteca.adicionar(Livro("Vidas Secas", "Graciliano Ramos"))
biblioteca.adicionar(Livro("Capitães da Areia", "Jorge Amado"))

pedidos = [("emprestar", "dom casmurro", "Sol"), ("emprestar", "Dom Casmurro", "Ana"),
           ("devolver", "Vidas Secas", None), ("emprestar", "Grande Sertão", "Ana"),
           ("devolver", "Dom Casmurro", None)]
for acao, titulo, socio in pedidos:
    try:
        livro = biblioteca.buscar(titulo)
        if acao == "emprestar":
            livro.emprestar(socio)
        else:
            livro.devolver()
        print(f"OK: {livro}")
    except LivroIndisponivel as erro:
        print(f"Não é possível: {erro}")
    except KeyError as erro:
        print(f"Não existe o título {erro}")
print(f"Disponíveis: {len(biblioteca.disponiveis())} de {len(biblioteca.livros)}")

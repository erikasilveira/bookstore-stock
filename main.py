from typing import Optional, Generator

# Classe Livro
class Livro:
    def __init__(self, isbn, titulo, autor, ano, quantidade, preco, vendas=0):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.quantidade = quantidade
        self.preco = preco
        self.vendas = vendas

    def __str__(self):
        return f"{self.titulo} ({self.isbn}) - {self.quantidade} un. - R${self.preco}"

# Nó da Árvore Binária
class NoBST:
    def __init__(self, livro):
        self.livro = livro
        self.esq = None
        self.dir = None

# Árvore Binária (BST)
class BST:
    def __init__(self):
        self.raiz = None

    def inserir(self, livro):
        if self.raiz is None:
            self.raiz = NoBST(livro)
            return

        atual = self.raiz

        while True:
            if livro.titulo.lower() < atual.livro.titulo.lower():
                if atual.esq is None:
                    atual.esq = NoBST(livro)
                    break
                atual = atual.esq
            else:
                if atual.dir is None:
                    atual.dir = NoBST(livro)
                    break
                atual = atual.dir

    def remover(self, titulo):
        self.raiz = self._remover(self.raiz, titulo.lower())

    def _remover(self, no, titulo):
        if no is None:
            return None

        if titulo < no.livro.titulo.lower():
            no.esq = self._remover(no.esq, titulo)
        elif titulo > no.livro.titulo.lower():
            no.dir = self._remover(no.dir, titulo)
        else:
            # Zero ou 1 filho
            if no.esq is None:
                return no.dir
            if no.dir is None:
                return no.esq

            # Dois filhos
            menor = self._minimo(no.dir)
            no.livro = menor.livro
            no.dir = self._remover(no.dir, menor.livro.titulo.lower())

        return no

    def _minimo(self, no):
        while no.esq:
            no = no.esq
        return no

    def listar(self):
        lista = []
        self._inorder(self.raiz, lista)
        return lista

    def _inorder(self, no, lista):
        if not no:
            return
        self._inorder(no.esq, lista)
        lista.append(no.livro)
        self._inorder(no.dir, lista)

# Estoque
class Estoque:
    def __init__(self):
        self.por_isbn = {}  # Tabela hash
        self.bst = BST()  # Árvore ordenada por título
        self.historico = [] # Lista simples

    def inserir(self, livro):
        if livro.isbn in self.por_isbn:
            raise ValueError("ISBN já existe.")

        self.por_isbn[livro.isbn] = livro
        self.bst.inserir(livro)
        self.historico.append(f"Adicionado: {livro.titulo}")

    def remover(self, isbn):
        if isbn not in self.por_isbn:
            raise ValueError("ISBN não encontrado.")

        livro = self.por_isbn.pop(isbn)
        self.bst.remover(livro.titulo)
        self.historico.append(f"Removido: {livro.titulo}")

    def atualizar(self, isbn, **kwargs):
        if isbn not in self.por_isbn:
            raise ValueError("ISBN não encontrado.")

        livro = self.por_isbn[isbn]
        titulo_antigo = livro.titulo

        # Atualiza campos
        for campo, valor in kwargs.items():
            setattr(livro, campo, valor)

        # Se mudou o título, vai reorganizar a BST
        if livro.titulo != titulo_antigo:
            self.bst.remover(titulo_antigo)
            self.bst.inserir(livro)

        self.historico.append(f"Atualizado: {livro.titulo}")

    def buscar(self, isbn):
        return self.por_isbn.get(isbn)

    def listar(self):
        return self.bst.listar()

    def vender(self, isbn, qtd=1):
        livro = self.buscar(isbn)
        if not livro:
            raise ValueError("Livro não encontrado.")

        if livro.quantidade < qtd:
            raise ValueError("Estoque insuficiente.")

        livro.quantidade -= qtd
        livro.vendas += qtd
        self.historico.append(f"Venda: {livro.titulo} x{qtd}")

    def relatorio_mais_vendidos(self):
        return sorted(self.por_isbn.values(), key=lambda x: x.vendas, reverse=True)

# Menu
def menu():
    print("\n=== SISTEMA DE ESTOQUE DE LIVROS ===")
    print("1. Inserir livro")
    print("2. Remover livro")
    print("3. Atualizar livro")
    print("4. Buscar por ISBN")
    print("5. Listar todos os livros")
    print("6. Registrar venda")
    print("7. Relatório: Mais vendidos")
    print("0. Sair")

def main():
    estoque = Estoque()

    while True:
        menu()
        op = input("Escolha: ")

        if op == "1":
            isbn = input("ISBN: ")
            titulo = input("Título: ")
            autor = input("Autor: ")
            ano = int(input("Ano: "))
            qtd = int(input("Quantidade: "))
            preco = float(input("Preço: "))

            estoque.inserir(Livro(isbn, titulo, autor, ano, qtd, preco))
            print("Livro inserido!")

        elif op == "2":
            isbn = input("ISBN para remover: ")
            estoque.remover(isbn)
            print("Removido!")

        elif op == "3":
            isbn = input("ISBN do livro: ")
            campo = input("Campo para atualizar (titulo, autor, ano, quantidade, preco): ")
            valor = input("Novo valor: ")

            if campo in ["ano", "quantidade"]:
                valor = int(valor)
            elif campo == "preco":
                valor = float(valor)

            estoque.atualizar(isbn, **{campo: valor})
            print("Atualizado!")

        elif op == "4":
            isbn = input("ISBN: ")
            livro = estoque.buscar(isbn)
            print(livro if livro else "Não encontrado")

        elif op == "5":
            for l in estoque.listar():
                print(l)

        elif op == "6":
            isbn = input("ISBN: ")
            qtd = int(input("Quantidade: "))
            estoque.vender(isbn, qtd)
            print("Venda registrada!")

        elif op == "7":
            print("\n--- MAIS VENDIDOS ---")
            for l in estoque.relatorio_mais_vendidos():
                print(f"{l.titulo} — {l.vendas} vendas")

        elif op == "0":
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
    
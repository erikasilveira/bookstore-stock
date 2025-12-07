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

import tkinter as tk
from tkinter import messagebox

#lista de livros p teste
def carregar_livros_teste(estoque):
    livros_teste = [
        Livro("9788535914846", "1984", "George Orwell", 1949, 15, 32.50),
        Livro("9788595084753", "O Hobbit", "J. R. R. Tolkien", 1937, 20, 45.00),
        Livro("9788576573135", "Duna", "Frank Herbert", 1965, 8, 39.00),
        Livro("9786584442036", "Orgulho e Preconceito", "Jane Austen", 1813, 11, 22.00),
        Livro("9788532530803", "Moby Dick", "Herman Melville", 1851, 5, 27.00),
        Livro("9788522005236", "O Pequeno Príncipe", "Antoine de Saint-Exupéry", 1943, 30, 19.90),
        Livro("9780140449112", "Ilíada", "Homero", -750, 10, 29.90),
        Livro("9780140449082", "Odisseia", "Homero", -725, 10, 29.90),
        Livro("9780143131847", "Frankenstein", "Mary Shelley", 1818, 12, 24.90),
        Livro("9780141439846", "Drácula", "Bram Stoker", 1897, 8, 34.90),
        Livro("9788573266467", "Crime e Castigo", "Fiódor Dostoiévski", 1866, 14, 39.90),
        Livro("9788535921196", "Ensaio Sobre a Cegueira", "José Saramago", 1995, 16, 42.00),
    ]

    for livro in livros_teste:
        estoque.inserir(livro)

def abrir_gui():
    estoque = Estoque()
    carregar_livros_teste(estoque)
    janela = tk.Tk()
    janela.title("Sistema de Estoque de Livros")
    janela.geometry("500x400")

    tk.Label(janela, text="Sistema de Estoque", font=("Arial", 16)).pack(pady=10)

    # Botão: Listar livros
    def listar_livros():
        livros = estoque.listar()
        if not livros:
            messagebox.showinfo("Lista", "Nenhum livro cadastrado.")
        else:
            texto = "\n".join([str(l) for l in livros])
            messagebox.showinfo("Livros", texto)

    tk.Button(janela, text="Listar livros", command=listar_livros).pack(pady=5)

    # Botão: Inserir livro
    def inserir_livro():
        def salvar():
            try:
                estoque.inserir(Livro(
                    isbn_entry.get(),
                    titulo_entry.get(),
                    autor_entry.get(),
                    int(ano_entry.get()),
                    int(qtd_entry.get()),
                    float(preco_entry.get())
                ))
                messagebox.showinfo("OK", "Livro inserido!")
                popup.destroy()
            except Exception as e:
                messagebox.showerror("Erro", str(e))

        popup = tk.Toplevel(janela)
        popup.title("Inserir livro")

        tk.Label(popup, text="ISBN").pack(); isbn_entry = tk.Entry(popup); isbn_entry.pack()
        tk.Label(popup, text="Título").pack(); titulo_entry = tk.Entry(popup); titulo_entry.pack()
        tk.Label(popup, text="Autor").pack(); autor_entry = tk.Entry(popup); autor_entry.pack()
        tk.Label(popup, text="Ano").pack(); ano_entry = tk.Entry(popup); ano_entry.pack()
        tk.Label(popup, text="Quantidade").pack(); qtd_entry = tk.Entry(popup); qtd_entry.pack()
        tk.Label(popup, text="Preço").pack(); preco_entry = tk.Entry(popup); preco_entry.pack()

        tk.Button(popup, text="Salvar", command=salvar).pack(pady=10)

    tk.Button(janela, text="Inserir livro", command=inserir_livro).pack(pady=5)

    # Botão: Buscar livro
    def buscar():
        def fazer_busca():
            isbn = isbn_entry.get()
            livro = estoque.buscar(isbn)
            messagebox.showinfo("Resultado", str(livro) if livro else "Não encontrado")
            popup.destroy()

        popup = tk.Toplevel(janela)
        popup.title("Buscar por ISBN")
        tk.Label(popup, text="ISBN").pack()
        isbn_entry = tk.Entry(popup); isbn_entry.pack()
        tk.Button(popup, text="Buscar", command=fazer_busca).pack(pady=10)

    tk.Button(janela, text="Buscar livro", command=buscar).pack(pady=5)
    
    # Botão: Remover livro
    def remover_livro():
        def executar_remocao():
            try:
                isbn = isbn_entry.get()
                estoque.remover(isbn)
                messagebox.showinfo("OK", "Livro removido!")
                popup.destroy()
            except Exception as e:
                messagebox.showerror("Erro", str(e))

        popup = tk.Toplevel(janela)
        popup.title("Remover Livro")

        tk.Label(popup, text="ISBN do livro").pack()
        isbn_entry = tk.Entry(popup); isbn_entry.pack()

        tk.Button(popup, text="Remover", command=executar_remocao).pack(pady=10)

    tk.Button(janela, text="Remover livro", command=remover_livro).pack(pady=5)
    
    # Botão: Atualizar livro
    def atualizar_livro():
        def executar_atualizacao():
            try:
                isbn = isbn_entry.get()
                campo = campo_entry.get()
                novo = valor_entry.get()

                if campo in ["ano", "quantidade"]:
                    novo_convertido = int(novo)
                elif campo == "preco":
                    novo_convertido = float(novo)
                else:
                    novo_convertido = novo

                estoque.atualizar(isbn, **{campo: novo_convertido})
                messagebox.showinfo("OK", "Livro atualizado!")
                popup.destroy()

            except Exception as e:
                messagebox.showerror("Erro", str(e))

        popup = tk.Toplevel(janela)
        popup.title("Atualizar Livro")

        tk.Label(popup, text="ISBN").pack()
        isbn_entry = tk.Entry(popup); isbn_entry.pack()

        tk.Label(popup, text="Campo (titulo, autor, ano, quantidade, preco)").pack()
        campo_entry = tk.Entry(popup); campo_entry.pack()

        tk.Label(popup, text="Novo valor").pack()
        valor_entry = tk.Entry(popup); valor_entry.pack()

        tk.Button(popup, text="Atualizar", command=executar_atualizacao).pack(pady=10)

    tk.Button(janela, text="Atualizar livro", command=atualizar_livro).pack(pady=5)

    # Botão: Registrar Venda
    def registrar_venda():
        def confirmar():
            try:
                isbn = isbn_entry.get().strip()
                qtd = int(qtd_entry.get().strip())

                estoque.vender(isbn, qtd)
                messagebox.showinfo("OK", "Venda registrada!")
                popup.destroy()
            except Exception as e:
                messagebox.showerror("Erro", str(e))

        popup = tk.Toplevel(janela)
        popup.title("Registrar Venda")

        tk.Label(popup, text="ISBN").pack()
        isbn_entry = tk.Entry(popup)
        isbn_entry.pack()

        tk.Label(popup, text="Quantidade").pack()
        qtd_entry = tk.Entry(popup)
        qtd_entry.pack()

        tk.Button(popup, text="Confirmar", command=confirmar).pack(pady=10)

    tk.Button(janela, text="Registrar venda", command=registrar_venda).pack(pady=5)
    
    # Botão: Relatório de Mais Vendidos
    def mais_vendidos():
        livros = estoque.relatorio_mais_vendidos()
        if not livros:
            messagebox.showinfo("Relatório", "Nenhum livro cadastrado.")
        else:
            texto = "\n".join([f"{l.titulo} — {l.vendas} vendas" for l in livros])
            messagebox.showinfo("Mais Vendidos", texto)

    tk.Button(janela, text="Mais vendidos", command=mais_vendidos).pack(pady=5)

    # Sair
    tk.Button(janela, text="Sair", command=janela.destroy).pack(pady=20)

    janela.mainloop()

if __name__ == "__main__":
    abrir_gui()
    
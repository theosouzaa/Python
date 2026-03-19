import tkinter as tk
from math import sin, cos, tan, log, sqrt, pi, e

class CalculadoraCientifica:
    def __init__(self, master):
        self.master = master
        master.title("Calculadora Científica")
        master.geometry("400x600")
        master.configure(bg="lightgray")

        self.entrada = tk.Entry(master, font=("Arial", 20), bd=10, insertwidth=2, width=22, borderwidth=4)
        self.entrada.grid(row=0, column=0, columnspan=4, pady=20)

        self.criar_botoes()

    def criar_botoes(self):
        botoes = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
            ('sin', 5, 0), ('cos', 5, 1), ('tan', 5, 2), ('log', 5, 3),
            ('√', 6, 0), ('π', 6, 1), ('e', 6, 2), ('C', 6, 3)
        ]

        for (texto, linha, coluna) in botoes:
            if texto == '=':
                botao = tk.Button(self.master, text=texto, padx=20, pady=20, font=("Arial", 14),
                                command=self.calcular)
            elif texto == 'C':
                botao = tk.Button(self.master, text=texto, padx=20, pady=20, font=("Arial", 14),
                                command=self.limpar)
            else:
                botao = tk.Button(self.master, text=texto, padx=20, pady=20, font=("Arial", 14),
                                command=lambda t=texto: self.adicionar(t))
            botao.grid(row=linha, column=coluna, padx=5, pady=5)

    def adicionar(self, valor):
        self.entrada.insert(tk.END, valor)

    def limpar(self):
        self.entrada.delete(0, tk.END)

    def calcular(self):
        try:
            expressao = self.entrada.get()
            expressao = expressao.replace('π', str(pi)).replace('e', str(e)).replace('√', 'sqrt')
            resultado = eval(expressao, {"__builtins__": None}, {
                "sin": sin,
                "cos": cos,
                "tan": tan,
                "log": log,
                "sqrt": sqrt,
                "pi": pi,
                "e": e
            })
            self.entrada.delete(0, tk.END)
            self.entrada.insert(tk.END, str(resultado))
        except Exception as e:
            self.entrada.delete(0, tk.END)
            self.entrada.insert(tk.END, "Erro")

if __name__ == "__main__":
    root = tk.Tk()
    calculadora = CalculadoraCientifica(root)
    root.mainloop()

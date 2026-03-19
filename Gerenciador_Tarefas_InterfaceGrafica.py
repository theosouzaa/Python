import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

ARQUIVO_TAREFAS = "tarefas.json"

class GerenciadorTarefas:
    def __init__(self, master):
        self.master = master
        master.title("Gerenciador de Tarefas")
        master.geometry("500x400")
        master.configure(bg="lightgray")

        self.tarefas = []
        self.carregar_tarefas()

        self.lista_tarefas = tk.Listbox(master, font=("Arial", 12), width=50)
        self.lista_tarefas.pack(pady=10)

        self.atualizar_lista()

        frame_botoes = tk.Frame(master, bg="lightgray")
        frame_botoes.pack(pady=10)

        btn_adicionar = tk.Button(frame_botoes, text="Adicionar", width=12, command=self.adicionar_tarefa)
        btn_adicionar.grid(row=0, column=0, padx=5)

        btn_editar = tk.Button(frame_botoes, text="Editar", width=12, command=self.editar_tarefa)
        btn_editar.grid(row=0, column=1, padx=5)

        btn_excluir = tk.Button(frame_botoes, text="Excluir", width=12, command=self.excluir_tarefa)
        btn_excluir.grid(row=0, column=2, padx=5)

        btn_salvar = tk.Button(frame_botoes, text="Salvar", width=12, command=self.salvar_tarefas)
        btn_salvar.grid(row=0, column=3, padx=5)

    def adicionar_tarefa(self):
        titulo = simpledialog.askstring("Adicionar Tarefa", "Título da tarefa:")
        if titulo:
            descricao = simpledialog.askstring("Adicionar Tarefa", "Descrição da tarefa:")
            self.tarefas.append({"titulo": titulo, "descricao": descricao})
            self.atualizar_lista()

    def editar_tarefa(self):
        indice = self.lista_tarefas.curselection()
        if indice:
            i = indice[0]
            tarefa = self.tarefas[i]
            novo_titulo = simpledialog.askstring("Editar Tarefa", "Novo título:", initialvalue=tarefa["titulo"])
            if novo_titulo:
                nova_descricao = simpledialog.askstring("Editar Tarefa", "Nova descrição:", initialvalue=tarefa["descricao"])
                self.tarefas[i] = {"titulo": novo_titulo, "descricao": nova_descricao}
                self.atualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Selecione uma tarefa para editar.")

    def excluir_tarefa(self):
        indice = self.lista_tarefas.curselection()
        if indice:
            i = indice[0]
            confirmar = messagebox.askyesno("Confirmar Exclusão", "Tem certeza que deseja excluir esta tarefa?")
            if confirmar:
                del self.tarefas[i]
                self.atualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Selecione uma tarefa para excluir.")

    def atualizar_lista(self):
        self.lista_tarefas.delete(0, tk.END)
        for tarefa in self.tarefas:
            self.lista_tarefas.insert(tk.END, tarefa["titulo"])

    def salvar_tarefas(self):
        with open(ARQUIVO_TAREFAS, "w") as f:
            json.dump(self.tarefas, f)
        messagebox.showinfo("Salvar", "Tarefas salvas com sucesso!")

    def carregar_tarefas(self):
        if os.path.exists(ARQUIVO_TAREFAS):
            with open(ARQUIVO_TAREFAS, "r") as f:
                self.tarefas = json.load(f)

if __name__ == "__main__":
    root = tk.Tk()
    app = GerenciadorTarefas(root)
    root.mainloop()
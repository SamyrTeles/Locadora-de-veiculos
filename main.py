import tkinter as tk
from tkinter import messagebox
from sistema import Sistema
from veiculos import *

class Mainframe:
    def __init__(self, root):
        self.estado_calculo = 0 
        self.indice_temporario = None
        self.estado_alugar = 0
        self.dias_por_veiculo = {}  # Dicionário para armazenar dias alugados

        self.root = root
        self.root.title("Locadora de Veículos")
        self.root.geometry("900x900")
        self.root.configure(bg='white')
        root.resizable(False, False)

        self.sistema = Sistema()

#----------------------------------Imagem e entrada dos números----------------------------------------------------------------
        self.bg_img = tk.PhotoImage(file="Locadora Ribamar.png")
        self.bg_label = tk.Label(root, image=self.bg_img)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.entrada_label = tk.Label(root, text="Número:", bg="white", height=1)
        self.entrada_label.place(x=140, y=510)
        self.entrada = tk.Entry(root)
        self.entrada.place(x=200, y=510, width=100, height=25)

        # Botões de ação
        self.btn_listar = tk.Button(root, text="Listar Todos", command=self.listar_todos)
        self.btn_listar.place(x=560, y=500)

        self.btn_calcular = tk.Button(root, text="Calcular Aluguel", command=self.calcular_aluguel)
        self.btn_calcular.place(x=560, y=530)

        self.btn_listar_carros = tk.Button(root, text="Listar Carros", command=self.listar_carros)
        self.btn_listar_carros.place(x=340, y=500)

        self.btn_listar_motos = tk.Button(root, text="Listar Motos", command=self.listar_motos)
        self.btn_listar_motos.place(x=450, y=500)

        self.btn_alugar = tk.Button(root, text="Alugar Veículo", command=self.alugar_veiculo)
        self.btn_alugar.place(x=340, y=530)

        self.btn_devolver = tk.Button(root, text="Devolver Veículo", command=self.devolver_veiculo)
        self.btn_devolver.place(x=450, y=530)

        self.output_label = tk.Label(root, text="Resumo de Ações", bg="white", anchor='nw', justify='left')
        self.output_label.place(x=200, y=560, width=550, height=150)

#------------------------------------------------------------------------------------------------------------------------------

    # Métodos
    def listar_todos(self):
        texto = "\n".join([f"{i+1}. {veiculos}" for i, veiculos in enumerate(self.sistema.veiculos)])
        self.output_label.config(text=f"Resumo:\n{texto}")

    def listar_carros(self):
        carros = [veiculo_carro for veiculo_carro in self.sistema.veiculos if veiculo_carro.tipo == "Carro"]
        texto = "\n".join([f"{i+1}. {veiculo_carro}" for i, veiculo_carro in enumerate(carros)])
        self.output_label.config(text=f"Resumo:\n{texto}")

    def listar_motos(self):
        motos = [veiculo_moto for veiculo_moto in self.sistema.veiculos if veiculo_moto.tipo == "Moto"]
        texto = "\n".join([f"{i+1}. {veiculo_moto}" for i, veiculo_moto in enumerate(motos)])
        self.output_label.config(text=f"Resumo:\n{texto}")

    def calcular_aluguel(self):
        try:
            if self.estado_calculo == 0:
                self.indice_temporario = int(self.entrada.get())
                if not (1 <= self.indice_temporario <= len(self.sistema.veiculos)):
                    raise ValueError("Índice inválido")
                self.output_label.config(text="Agora, digite a quantidade de dias e clique novamente.")
                self.entrada.delete(0, tk.END)
                self.estado_calculo = 1

            elif self.estado_calculo == 1:
                dias = int(self.entrada.get())
                if dias <= 0:
                    raise ValueError("Quantidade de dias deve ser positiva")

                #Saber qual veiculo será usado para o calculo
                veiculo = self.sistema.veiculos[self.indice_temporario - 1]
                valor = veiculo.preco_diaria * dias
                self.output_label.config(
                    text=f"Resumo:\n{veiculo.nome} por {dias} dias: R$ {valor:.2f}"
                )
                self.estado_calculo = 0
                self.indice_temporario = None
                self.entrada.delete(0, tk.END)

        except Exception:
            messagebox.showerror("Erro", str("Nenhum número digitado!"))
            self.estado_calculo = 0
            self.indice_temporario = None
            self.entrada.delete(0, tk.END)

    def alugar_veiculo(self):
        try:
            #estado_alugar serve para separar as etapas, 0 é a primeira etapa, 1 a segunda
            if self.estado_alugar == 0:
                self.indice_alugar_temporario = int(self.entrada.get())
                if not (1 <= self.indice_alugar_temporario <= len(self.sistema.veiculos)):
                    raise ValueError("Índice inválido")
                self.output_label.config(text="Digite a quantidade de dias e clique novamente para confirmar o aluguel.")
                self.entrada.delete(0, tk.END)
                self.estado_alugar = 1

            elif self.estado_alugar == 1:
                dias = int(self.entrada.get())
                if dias <= 0:
                    raise ValueError("Quantidade de dias deve ser positiva")
                self.sistema.alugar_veiculo(self.indice_alugar_temporario, dias)
                self.dias_por_veiculo[self.indice_alugar_temporario] = dias 
                veiculo = self.sistema.veiculos[self.indice_alugar_temporario - 1]
                self.output_label.config(
                    text=f"Resumo:\n{veiculo.nome} alugado por {dias} dias!"
                )
                self.estado_alugar = 0
                self.indice_alugar_temporario = None
                self.entrada.delete(0, tk.END)

        except Exception:
            messagebox.showerror("Erro", str("Nenhum número digitado!"))
            self.estado_alugar = 0
            self.indice_alugar_temporario = None
            self.entrada.delete(0, tk.END)

    def devolver_veiculo(self):
            try:
                indice = int(self.entrada.get())
                self.sistema.devolver_veiculo(indice, km_rodados=100, combustivel_gasto=2)  # valores fixos
                dias = self.dias_por_veiculo.get(indice, "tempo desconhecido")
                veiculo = self.sistema.veiculos[indice - 1]
                self.output_label.config(
                    text=f"Resumo:\n{veiculo.nome} alugado por {dias} dias e devolvido com sucesso no valor de R$: {veiculo.preco_diaria * dias} "
            )
                self.entrada.delete(0, tk.END)
            except Exception as e:
                messagebox.showerror("Erro", str(e))


if __name__ == '__main__':
    root = tk.Tk()
    app = Mainframe(root)
    root.mainloop()

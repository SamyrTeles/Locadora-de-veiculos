from typing import List
from veiculos import Carro, Moto, Veiculo

class Sistema:
    def __init__(self):
        self.veiculos: List[Veiculo] = []
        self._inicializar_veiculos()

    def _inicializar_veiculos(self):
        self.veiculos.extend([
            Carro("Fiat Uno", 50000.0, 120.0),
            Carro("Volkswagen Gol", 35000.0, 140.0),
            Carro("Ford Ka", 20000.0, 120.0),
            Carro("Chevrolet Onix", 15000.0, 160.0),
            Moto("Honda CG 160", 30000.0, 80.0),
            Moto("Yamaha Factor", 25000.0, 80.0),
            Moto("Honda Biz", 40000.0, 60.0),
            Moto("Yamaha MT-03", 10000.0, 80.0)
        ])

    def alugar_veiculo(self, indice: int, dias: int):
        if not 1 <= indice <= len(self.veiculos):
            raise ValueError("Índice de veículo inválido")
        veiculo = self.veiculos[indice - 1]
        veiculo.alugar()

    def devolver_veiculo(self, indice: int, km_rodados: float, combustivel_gasto: int):
        if not 1 <= indice <= len(self.veiculos):
            raise ValueError("Índice de veículo inválido")
        veiculo = self.veiculos[indice - 1]
        veiculo.devolver(km_rodados, combustivel_gasto)

    def calcular_aluguel(self, indice: int, dias: int):
        if not 1 <= indice <= len(self.veiculos):
            raise ValueError("Índice de veículo inválido")
        if dias <= 0:
            raise ValueError("O número de dias deve ser positivo")

        veiculo = self.veiculos[indice - 1]
        valor_total = veiculo.preco_diaria * dias
        print(f"\nO aluguel do veículo {veiculo.nome} por {dias} dias custará R$ {valor_total:.2f}")

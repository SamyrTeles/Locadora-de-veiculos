from abc import ABC, abstractmethod

class Veiculo(ABC):
    def __init__(self, nome: str, quilometragem: float, preco_diaria: float):
        self.nome = nome
        self.quilometragem = quilometragem
        self.disponivel = True
        self.nivel_combustivel = 10
        self.preco_diaria = preco_diaria

    def __str__(self):
        status = "✔️ Disponível" if self.disponivel else "❌ Alugado"
        return (
            f"{self.nome} | {status} | "
            f"{self.quilometragem:.0f} km | "
            f"Combustível: {self.nivel_combustivel}/10 | "
            f"R$ {self.preco_diaria:.2f}/dia"
        )

    def alugar(self):
        if not self.disponivel:
            raise ValueError("Veículo não está disponível para aluguel")
        self.disponivel = False

    def devolver(self, quilometros_rodados: float, combustivel_gasto: int):
        if self.disponivel:
            raise ValueError("Veículo não está alugado")
        if quilometros_rodados < 0:
            raise ValueError("Quilometragem inválida")
        if combustivel_gasto < 0 or combustivel_gasto > 10:
            raise ValueError("Consumo de combustível inválido")

        self.quilometragem += quilometros_rodados
        self.nivel_combustivel -= combustivel_gasto
        if self.nivel_combustivel < 0:
            self.nivel_combustivel = 0
        self.disponivel = True

class Carro(Veiculo):
    def __init__(self, nome: str, quilometragem: float, preco_diaria: float):
        super().__init__(nome, quilometragem, preco_diaria)
        self.tipo = "Carro"

class Moto(Veiculo):
    def __init__(self, nome: str, quilometragem: float, preco_diaria: float):
        super().__init__(nome, quilometragem, preco_diaria)
        self.tipo = "Moto"

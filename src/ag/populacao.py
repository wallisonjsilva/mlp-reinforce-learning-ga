import math
import random

class Populacao:
    def __init__(self, tamanhoPopulacao, qtdeGenes):
        self.tamanhoPopulacao = tamanhoPopulacao
        self.qtdeGenes = qtdeGenes
        self.cromossomos = []

    def inicializar_populacao(self):
        for p in range(self.tamanhoPopulacao):
            genes = []
            numero = p

            for g in range(self.qtdeGenes):
                genes.append(random.random() * 2 - 1)

            self.cromossomos.append({ "genes": genes, "fitness": 0.0, "numero": numero })

    def destruir_populacao(self):
        self.cromossomos = []

    def substituir_cromossomo(self, indice, novo_cromossomo):
        if 0 <= indice < len(self.cromossomos):
            self.cromossomos[indice] = novo_cromossomo

    def gerar_novo_cromossomo(self, numero):
        genes = []
        for g in range(self.qtdeGenes):
            genes.append(random.random() * 2 - 1)

        return { "genes": genes, "fitness": 0.0, "numero": numero }
    
    def exibir_populacao(self):
        for c in self.cromossomos:
            print(f"Número: {c['numero']}, Genes: {c['genes']}, Fitness: {c['fitness']:.2f}")
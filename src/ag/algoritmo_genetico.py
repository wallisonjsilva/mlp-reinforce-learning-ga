import src.calc.funcoes as f

import random
import math

class AlgoritmoGenetico:
    def __init__(self, taxa_mutacao, taxa_selecao, taxa_crossover, populacao):
        self.populacao = populacao
        self.taxa_mutacao = taxa_mutacao
        self.taxa_selecao = taxa_selecao
        self.taxa_crossover = taxa_crossover

        self.soma = 0
        self.cromossomo_filho_um = []
        self.cromossomo_filho_dois = []
        self.cromossomo_mae = []
        self.cromossomo_pai = []

        self.tamanho_populacao = 0
        self.qtde_genes = 0
        self.aptidao = 0.0

        self.funcoes = f

    def inicializar_populacao(self):
        self.populacao.inicializar_populacao()
        self.tamanho_populacao = self.populacao.tamanho
        self.qtde_genes = self.populacao.qtde_genes

    
    def mutacao_uniforme(self, cromossomo_filho):
        sorte = 0.0
        probabilidade = 0.0

        filho_mutacao = []

        for i in range(self.qtde_genes):
            probabilidade = random.uniform(0, 1)

            if probabilidade < self.taxa_mutacao:
                sorte = random.uniform(0, 1)
                if sorte < 0.5:
                    filho_mutacao[i] = cromossomo_filho[i] + (random.random() * 2 - 1)
                else:
                    filho_mutacao[i] = cromossomo_filho[i] - (random.random() * 2 - 1)
            else:
                filho_mutacao[i] = cromossomo_filho[i]

        return filho_mutacao
    
    def crossover_um_ponto(self, cromossomo_mae, cromossomo_pai):
        ponto_corte = math.floor(random.random() * self.qtde_genes)
        
        for i in range(self.qtde_genes):
            if i < ponto_corte:
                self.cromossomo_filho_um[i] = cromossomo_mae[i]
                self.cromossomo_filho_dois[i] = cromossomo_pai[i]
            else:
                self.cromossomo_filho_um[i] = cromossomo_pai[i]
                self.cromossomo_filho_dois[i] = cromossomo_mae[i]

    def crossover_dois_ponto(self, cromossomo_mae, cromossomo_pai):
        ponto_corte_um = 0
        ponto_corte_dois = 0

        while True:
            ponto_corte_um = math.floor(random.random() * self.qtde_genes - 1)
            ponto_corte_dois = math.floor(random.random() * self.qtde_genes - 1)

            if ponto_corte_um > ponto_corte_dois:
                aux = ponto_corte_dois
                ponto_corte_dois = ponto_corte_um
                ponto_corte_um = aux

                break
            elif ponto_corte_um != ponto_corte_dois:
                break

        for i in range(self.qtde_genes):
            if i >= ponto_corte_um and i <= ponto_corte_dois:
                self.cromossomo_filho_um[i] = cromossomo_mae[i]
                self.cromossomo_filho_dois[i] = cromossomo_pai[i]
            else:
                self.cromossomo_filho_um[i] = cromossomo_pai[i]
                self.cromossomo_filho_dois[i] = cromossomo_mae[i]

    def selecao_aleatoria(self):
        return math.floor(random.random() * self.tamanho_populacao)
    
    def selecao_roleta(self):
        limite = random.random() * self.soma
        selecao = 0.0

        for i in range(self.tamanho_populacao):
            selecao += self.populacao.cromossomos[i].fitness
            if selecao >= limite:
                return i

    def selecao_torneio(self, tamanho_torneio=3):
        indices_torneio = random.sample(range(self.tamanho_populacao), tamanho_torneio)
        melhor_individuo = max(indices_torneio, key=lambda i: self.populacao.cromossomos[i].fitness)
        return melhor_individuo
    
    def selecionar_individuo(self, tipo_selecao):
        if tipo_selecao == "roleta":
            self.cromossomo_pai = self.populacao.cromossomos[self.selecao_roleta()].genes
        elif tipo_selecao == "torneio":
            self.cromossomo_pai = self.populacao.cromossomos[self.selecao_torneio()].genes
        elif tipo_selecao == "aleatoria":
            self.cromossomo_pai = self.populacao.cromossomos[self.selecao_aleatoria()].genes
        else:
            raise ValueError("Tipo de seleção inválido.")

    def selecionar_individuos(self, tipo_selecao):
        if tipo_selecao == "roleta":
            self.cromossomo_pai = self.populacao.cromossomos[self.selecao_roleta()].genes
            self.cromossomo_mae = self.populacao.cromossomos[self.selecao_roleta()].genes
        elif tipo_selecao == "torneio":
            self.cromossomo_pai = self.populacao.cromossomos[self.selecao_torneio()].genes
            self.cromossomo_mae = self.populacao.cromossomos[self.selecao_torneio()].genes
        elif tipo_selecao == "aleatoria":
            self.cromossomo_pai = self.populacao.cromossomos[self.selecao_aleatoria()].genes
            self.cromossomo_mae = self.populacao.cromossomos[self.selecao_aleatoria()].genes
        else:
            raise ValueError("Tipo de seleção inválido.")

    def soma_total_aptidao(self):
        self.soma = 0.0
        for i in range(self.tamanho_populacao):
            self.soma += self.populacao.cromossomos[i].fitness

    def calcular_aptidao(self, aptidao_atual):
        self.aptidao = self.funcoes.funcao_aptidao(aptidao_atual)

    def substituir_cromossomo(self, indice, novo_cromossomo):
        self.populacao.substituir_cromossomo(indice, novo_cromossomo)

if __name__ == "__main__":
    print(math.floor(random.random() * 10))
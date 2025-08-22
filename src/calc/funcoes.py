import math

class Funcoes:
    def __init__(self):
        pass

    def funcao_aptidao(self):
        return 0.0

    def funcao_linear(self, x):
        return x
    
    def funcao_sigmoide(self, x):
        return 1 / (1 + math.exp(-x))

    def funcao_tangente_hiperbolica(self, x):
        return math.tanh(x)

    def funcao_relu(self, x):
        return max(0, x)
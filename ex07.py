################################################################
# Descrição: Lê um vetor A com 20 inteiros e constrói o vetor B, em que cada B[i] é o somatório de 1 até A[i].
# Parâmetros de entrada: 20 valores inteiros para o vetor A.
# Valores de saída: Os elementos do vetor B.
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

A = []
for i in range(20):
    A.append(int(input(f"A[{i + 1}]: ")))

B = []
for valor in A:
    soma = 0
    for n in range(1, valor + 1):
        soma = soma + n
    B.append(soma)

print("Vetor B:")
for i in range(20):
    print(f"B[{i + 1}] = {B[i]}")

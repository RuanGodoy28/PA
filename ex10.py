################################################################
# Descrição: Lê um vetor A com 10 inteiros e apresenta o total de ímpares e o percentual de ímpares em relação ao total.
# Parâmetros de entrada: 10 valores inteiros para o vetor A.
# Valores de saída: Quantidade de elementos ímpares e seu percentual.
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

A = []
for i in range(10):
    A.append(int(input(f"A[{i + 1}]: ")))

impares = 0
for valor in A:
    if valor % 2 != 0:
        impares = impares + 1

percentual = impares / len(A) * 100

print(f"Total de elementos ímpares: {impares}")
print(f"Percentual de ímpares: {percentual:.2f}%")

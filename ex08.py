################################################################
# Descrição: Lê um vetor A com 15 reais e constrói B: índice par -> A/2; índice ímpar -> A*1.5 (índices de Python, iniciando em 0).
# Parâmetros de entrada: 15 valores reais para o vetor A.
# Valores de saída: Os elementos do vetor B.
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

A = []
for i in range(15):
    A.append(float(input(f"A[{i}]: ")))

B = []
for i in range(15):
    if i % 2 == 0:
        B.append(A[i] / 2)
    else:
        B.append(A[i] * 1.5)

print("Vetor B:")
for i in range(15):
    print(f"B[{i}] = {B[i]}")

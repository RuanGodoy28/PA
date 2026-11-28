################################################################
# Descrição: Lê vetores A (valores divisíveis por 2 ou 3) e B (valores que não sejam múltiplos de 5), 12 elementos cada, e junta-os em C.
# Parâmetros de entrada: 12 valores inteiros para A e 12 valores inteiros para B (validados pelo programa).
# Valores de saída: Os 24 elementos do vetor C (A seguido de B).
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

A = []
while len(A) < 12:
    valor = int(input(f"A[{len(A) + 1}] (divisível por 2 ou 3): "))
    if valor % 2 == 0 or valor % 3 == 0:
        A.append(valor)
    else:
        print("Valor inválido! Deve ser divisível por 2 ou 3.")

B = []
while len(B) < 12:
    valor = int(input(f"B[{len(B) + 1}] (não múltiplo de 5): "))
    if valor % 5 != 0:
        B.append(valor)
    else:
        print("Valor inválido! Não pode ser múltiplo de 5.")

C = A + B

print("Vetor C:")
for i in range(len(C)):
    print(f"C[{i + 1}] = {C[i]}")

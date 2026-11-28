################################################################
# Descrição: Lê 20 temperaturas em graus Celsius em um vetor e apresenta a menor, a maior e a média.
# Parâmetros de entrada: 20 valores reais (temperaturas em °C).
# Valores de saída: Menor, maior e média das temperaturas lidas.
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

A = []
for i in range(20):
    A.append(float(input(f"Temperatura {i + 1} (°C): ")))

menor = A[0]
maior = A[0]
soma = 0.0
for temp in A:
    if temp < menor:
        menor = temp
    if temp > maior:
        maior = temp
    soma = soma + temp

media = soma / len(A)

print(f"Menor temperatura: {menor:.2f} °C")
print(f"Maior temperatura: {maior:.2f} °C")
print(f"Média das temperaturas: {media:.2f} °C")

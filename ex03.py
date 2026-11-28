################################################################
# Descrição: Lê valores numéricos enquanto forem positivos (>= 0) e apresenta somatório, média e total de valores lidos.
# Parâmetros de entrada: Valores numéricos digitados pelo usuário; um valor negativo encerra a leitura.
# Valores de saída: Somatório, média e quantidade de valores lidos.
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

soma = 0.0
quantidade = 0

valor = float(input("Digite um valor (negativo para encerrar): "))
while valor >= 0:
    soma = soma + valor
    quantidade = quantidade + 1
    valor = float(input("Digite um valor (negativo para encerrar): "))

print(f"Somatório: {soma}")
if quantidade > 0:
    print(f"Média: {soma / quantidade}")
else:
    print("Média: não é possível calcular (nenhum valor lido)")
print(f"Total de valores lidos: {quantidade}")

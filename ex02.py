################################################################
# Descrição: Calcula o total de grãos de trigo em um tabuleiro de xadrez (1 grão na 1ª casa, dobrando a cada casa até a 64ª).
# Parâmetros de entrada: Nenhum.
# Valores de saída: O somatório total de grãos nas 64 casas.
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

graos_casa = 1
total = 0

for casa in range(1, 65):
    total = total + graos_casa
    graos_casa = graos_casa * 2

print(f"Total de grãos de trigo no tabuleiro: {total}")

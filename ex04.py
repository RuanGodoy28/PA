################################################################
# Descrição: Calcula a área de cada cômodo de uma residência e a área total acumulada.
# Parâmetros de entrada: Nome, largura e comprimento (em metros) de cada cômodo e a confirmação (SIM/NÃO) para continuar.
# Valores de saída: Área de cada cômodo e a área total da residência em m².
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

area_total = 0.0
continuar = "SIM"

while continuar == "SIM":
    nome = input("Nome do cômodo: ")
    largura = float(input("Largura (m): "))
    comprimento = float(input("Comprimento (m): "))

    area = largura * comprimento
    area_total = area_total + area
    print(f"Área de {nome}: {area:.2f} m²")

    continuar = input("Deseja calcular outro cômodo? (SIM/NÃO): ").strip().upper()
    while continuar not in ("SIM", "NÃO", "NAO"):
        continuar = input("Resposta inválida. Digite SIM ou NÃO: ").strip().upper()
    if continuar == "NAO":
        continuar = "NÃO"

print(f"Área total da residência: {area_total:.2f} m²")

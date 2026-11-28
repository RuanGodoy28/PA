################################################################
# Descrição: Apresenta as potências de base 3 com expoente de 0 a 15, sem usar o operador de exponenciação (usa laço).
# Parâmetros de entrada: Nenhum.
# Valores de saída: Os valores 1, 3, 9, 27, ... 14348907.
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

BASE = 3

for expoente in range(0, 16):
    resultado = 1  # qualquer número diferente de zero elevado a 0 é 1
    for _ in range(expoente):
        resultado = resultado * BASE
    print(f"{BASE} elevado a {expoente} = {resultado}")

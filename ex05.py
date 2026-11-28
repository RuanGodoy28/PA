################################################################
# Descrição: Calcula o quociente inteiro da divisão de dois números usando laço (subtrações sucessivas), sem o operador //.
# Parâmetros de entrada: Dividendo e divisor (números inteiros).
# Valores de saída: Quantas vezes o divisor cabe no dividendo (quociente inteiro).
# Autor: [Ruan Thiago dos Santos Godoy]
################################################################

dividendo = int(input("Dividendo: "))
divisor = int(input("Divisor: "))

if divisor == 0:
    print("Erro: divisão por zero não é permitida.")
else:
    sinal = 1
    if (dividendo < 0) != (divisor < 0):
        sinal = -1

    resto = dividendo if dividendo >= 0 else -dividendo
    d = divisor if divisor >= 0 else -divisor

    quociente = 0
    while resto >= d:
        resto = resto - d
        quociente = quociente + 1

    quociente = quociente * sinal
    print(f"Quociente inteiro: {quociente}")

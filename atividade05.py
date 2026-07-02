# Solicita os dois números ao usuário
num1 = float(input("Número 1: "))
num2 = float(input("Número 2: "))

# Realiza as operações matemáticas
soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2

# Verifica se o segundo número é zero para evitar erro de divisão por zero
if num2 != 0:
    divisao = num1 / num2
else:
    divisao = "Não é possível dividir por zero"

# Exibe os resultados
print(f"\nSoma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")

# Se for número, exibe o resultado da divisão, caso contrário exibe a mensagem de erro
if type(divisao) == float:
    print(f"Divisão: {divisao}")
else:
    print(divisao)
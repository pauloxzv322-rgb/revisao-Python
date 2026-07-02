# Solicita as duas notas do aluno (convertendo para decimal/float)
nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))

# Calcula a média aritmética
media = (nota1 + nota2) / 2

# Exibe o resultado com uma casa decimal
print(f"Média: {media:.1f}")
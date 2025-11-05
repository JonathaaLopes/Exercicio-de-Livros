


# Lista de notas dos alunos
notas = [7.5, 8.0, 6.5, 9.0, 5.5, 7.0]

# Inicializa a variável para armazenar a soma das notas
soma_notas = 0

# Loop for para percorrer a lista de notas
for nota in notas:
    soma_notas += nota  # Adiciona cada nota à soma

# Calcula a média
media = soma_notas / len(notas)

# Exibe o resultado
print(f"A média da turma é: {media:.2f}")
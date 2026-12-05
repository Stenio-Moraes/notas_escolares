print("Desenvolvido em Python")
print("SISTEMA DE NOTAS ESCOLARES")
print("==========================")

estudante = input("Digite o nome do estudante(a):\n")

# ARMAZENAMENTO DAS NOTAS
list_notas = input("Digite as notas (separadas por virgulas):\n")
lista_notas = list_notas.split(",")
notas = [int(n) for n in lista_notas]

# CALCULO DA MEDIA
media = sum(notas) / len(lista_notas)

# SISTEMA DE AVALIACAO (Atraves da Media)
if media >= 90:
    avaliacao = "A"
elif 80 <= media < 90:
    avaliacao = "B"
elif 70 <= media < 80:
    avaliacao = "C"
elif 60 <= media < 70:
    avaliacao = "D"
elif media < 60:
    avaliacao = "F"

# SISTEMA DE ESTADO (Se passou ou reprovou)
if media >= 60:
    estado = "Passou"
else: estado = "Reprovou"

print("==========================")

# RESULTADOS
print("Notas:", notas)
print("Media:", media)
print("Avaliacao:", avaliacao)
print("Estado:", estado)
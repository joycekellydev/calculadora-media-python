total = 0
quantidade = 0

while True:
    nota = float(input("Digite uma nota: "))

    total += nota
    quantidade += 1

    continuar = input("Deseja adicionar outra nota? (s/n): ")

    if continuar.lower() == "n":
        break

if quantidade > 0:
    media = total / quantidade
    print(f"Média final: {media:.2f}")

    if media >= 7:
        print("Resultado: Aprovado")
    else:
        print("Resultado: Reprovado")
else:
    print("Nenhuma nota foi informada.")

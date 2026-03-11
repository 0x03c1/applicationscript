def calcular_media(notas):
    if not notas:
        raise ValueError("A lista de notas deve estar preenchida.")
    return sum(notas) / len(notas)


def main():
    notas = []
    for i in range(1, 5):
        nota = float(input(f"Digite um numero {i}: "))
        notas.append(nota)

    media = calcular_media(notas)
    print(f"A média das notas é: {media:.2f}")


if __name__ == "__main__":
    main()

while True:
    letra = input("Ingrese letra (espacio terminal): ")
    if letra == " ":
        break
    letra = letra.lower()
    if letra in "aeiou":
        print("vocal")
    else:
        print("consonante")
print("Programa finalizado")
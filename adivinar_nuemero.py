import random
secreto = random.randint(1,100)
while True:
    intento = int(input("adivina (1-100): "))
    if intento < secreto :
        print("demaciado bajo")
    elif intento > secreto:
        print("demaciado alto")
    else :
        print("¡correcto! era", secreto)
        break
print("juego terminado. El número era", secreto)
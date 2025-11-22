# def apresentar_texto():
#     print("texto")

# apresentar_texto()


# def soma(a, b):
#     print(a + b)

# soma(4, 5)

# def soma(a, b):
#     print(a + b)
#     return a + b

# resultado = soma(4, 5)
# print(resultado)

def somar(a, b):
    return a + b
def subtrair(a, b):
    return a - b
def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0:
        return "Erro: divisão por zero!"
    return a / b

resultado = dividir(4,0)
print(resultado)
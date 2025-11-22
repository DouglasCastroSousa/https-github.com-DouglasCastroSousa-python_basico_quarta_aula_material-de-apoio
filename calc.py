def soma(a, b):
    print(a + b)
def subtração(a, b):
    print(a - b)
def multiplicação(a, b):
    print(a * b)
def divisão(a, b):
    if b == 0:
        return "O valor 0 não pode"
    print(a / b)

def calculadora():
    while True:
        print("[+] soma")
        print("[-] subtração")
        print("[*] multiplicação")
        print("[/] divisão")
        print("[quit] Sair do código")
        
        operação = input("\nQual a sua operação? ")
        if operação == "quit":
            print("Saindo do código")
            break

        try:
            num1 = int(input("Qual o seu primeiro numero? "))
            num2 = int(input("Qual o seu segundo numero? "))

            if operação == '+':
                soma(num1,num2)
            elif operação == '-':
                subtração(num1,num2)
            elif operação == '*':
                multiplicação(num1,num2)
            elif operação == '/':
                divisão(num1,num2)
            else:
                print("Operação invalida, tente novamente")
        except:
            print("valor digitado incorreto")

calculadora()

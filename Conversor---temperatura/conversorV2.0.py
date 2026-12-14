def c_para_f():
    print("\n\nDigite um valor em Celsius para saber em fahrenheit.")
    valor = int(input("Digite o valor de Celsius: "))
    
    F = (valor * 9) / 5 + 32

    print("A conversão de Celsius para Fahreinhet: ", F)

def f_para_c():
    print("\n\nDigite um valor em fahrenheit para saber em Celsius.")
    valor = int(input("Digite o valor de Fahrenheit: "))

    C = ((valor - 32) * 5) / 9

    print("A conversão de Fahreinhet para Celsius: ", C)

def sair():
    exit()


while True:

    print("\n\n=== MENU DE OPÇÕES ===")
    print("1 - Calcular Celsius para Fahrenheit.")
    print("2 - Calcular Fahrenheit para Celsius.")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    match opcao:
        
        case "1":
            c_para_f()
        case "2":
            f_para_c()
        case "3":
            sair()
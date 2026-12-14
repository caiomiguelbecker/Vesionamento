def c_para_f():
    print("\n\nDigite um valor em Celsius para saber em fahrenheit.")
    valor = float(input("Digite o valor de Celsius: "))
    
    F = (valor * 9) / 5 + 32

    print("A conversão de Celsius para Fahreinhet: ", F)

def f_para_c():
    print("\n\nDigite um valor em fahrenheit para saber em Celsius.")
    valor = float(input("Digite o valor de Fahrenheit: "))

    C = ((valor - 32) * 5) / 9

    print("A conversão de Fahreinhet para Celsius: ", C)

def c_para_k():
    print("\n\nDigite um valor em Celsius para saber em Kelvin.")
    valor = float(input("Digite o valor de Celsius: "))
    
    K = valor + 273.15
    
    print("A conversão de Celsius para Kelvin: ", K)

def k_para_c():
    print("\n\nDigite um valor em Kelvin para saber em Celsius.")
    valor = float(input("Digite o valor de Kelvin: "))
    
    C = valor - 273.15

    print("A conversão de Kelvin para Celsius: ", C)

def f_para_k():
    print("\n\nDigite um valor em Fahrenheit para saber em Kelvin.")
    valor = float(input("Digite o valor de Fahrenheit: "))
    
    K = (valor - 32) * 5/9 + 273.15

    print("A conversão de Fahrenheit para Kelvin: ", K)

def k_para_f():
    print("\n\nDigite um valor em Kelvin para saber em Fahrenheit.")
    valor = float(input("Digite o valor de Kelvin: "))
    
    F = (valor - 273.15) * 9 / 5 + 32

    print("A conversão de Kelvin para Fahrenheit: ", F)

def c_para_r():
    print("\n\nDigite um valor em Celsius para saber em RØmer.")
    valor = float(input("Digite o valor de Celsius: "))
    
    Rø = (valor * 21 / 40) + 7.5

    print("A conversão de Celsius para RØmer: ", Rø)
    
def r_para_c():
    print("\n\nDigite um valor em RØmer para saber em Celsius.")
    valor = float(input("Digite o valor de RØmer: "))
    
    C = (valor - 7.5) * 40 / 21

    print("A conversão de RØmer para Celsius: ", C)

def c_para_n():
    print("\n\nDigite um valor em Celsius para saber em Newton.")
    valor = float(input("Digite o valor de Celsius: "))
    
    N = valor * 0.33

    print("A conversão de Celsius para Newton: ", N)

def n_para_c():
    print("\n\nDigite um valor em Newton para saber em Celsius.")
    valor = float(input("Digite o valor de Newton: "))
    
    C = valor * (100 / 33)

    print("A conversão de Newton para Celsius: ", C)

def sair():
    exit()


while True:

    print("\n\n=== MENU DE OPÇÕES ===")
    print("1 - Calcular Celsius para Fahrenheit.")
    print("2 - Calcular Fahrenheit para Celsius.")
    print("3 - Calcular Celsius para Kelvin.")
    print("4 - Calcular Kelvin para Celsius.")
    print("5 - Calcular Fahrenheit para Kelvin.")
    print("6 - Calcular Kelvin para Fahrenheit.")
    print("7 - Calcular Celsius para RØmer.")
    print("8 - Calcular RØmer para Celsius.")
    print("9 - Calcular Celsius para Newton.")
    print("10 - Calcular Newton para Celsius.")
    print("11 - Sair")

    opcao = input("Escolha uma opção: ")

    match opcao:
        
        case "1":
            c_para_f()
        case "2":
            f_para_c()
        case "3":
            c_para_k()
        case "4":
            k_para_c()   
        case "5":
            f_para_k()
        case "6":
            k_para_f()
        case "7":
            c_para_r()
        case "8":
            r_para_c()
        case "9":
            c_para_n()
        case "10":
            n_para_c()    
        case "11":
            sair()
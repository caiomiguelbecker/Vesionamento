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

def c_para_d():
    print("\n\nDigite um valor em Celsius para saber em Delisle.")
    valor = float(input("Digite o valor de Celsius: "))
    
    D = (100 - valor) * 1.5

    print("A conversão de Celsius para Delisle: ", D)
    
def d_para_c():
    print("\n\nDigite um valor em Delisle para saber em Celsius.")
    valor = float(input("Digite o valor de Delisle: "))
    
    C = 100 - (valor * 2 / 3)
    
    print("A conversão de Delisle para Celsius: ", C)

def c_para_r():
    print("\n\nDigite um valor em Celsius para saber em Réaumur.")
    valor = float(input("Digite o valor de Celsius: "))
    
    R = valor * 0.8
    
    print("A conversão de Celsius para Réaumur: ", R)

def r_para_c():
    print("\n\nDigite um valor em Réaumur para saber em Celsius.")
    valor = float(input("Digite o valor de Réaumur: "))
    
    C = valor * 1.25
    
    print("A conversão de Réaumur para Celsius: ", C)

def c_para_ran():
    print("\n\nDigite um valor em Celsius para saber em Rankine.")
    valor = float(input("Digite o valor de Celsius: "))
    
    R = (valor + 273.15) * 9 / 5
    
    print("A conversão de Celsius para Rankine: ", R)

def ran_para_c():
    print("\n\nDigite um valor em Rankine para saber em Celsius.")
    valor = float(input("Digite o valor de Rankine: "))
    
    C = (valor - 491.67) * 5 / 9
    
    print("A conversão de Rankine para Celsius: ", C)

def sair():
    exit()

def menu_1():
    
    while True:

        print("\n\n=== MENU DE OPÇÕES ===")
        print("1 - Calcular Celsius para Fahrenheit.")
        print("2 - Calcular Fahrenheit para Celsius.")
        print("3 - Calcular Celsius para Kelvin.")
        print("4 - Calcular Kelvin para Celsius.")
        print("5 - Calcular Fahrenheit para Kelvin.")
        print("6 - Calcular Kelvin para Fahrenheit.")
        print("0 - voltar")
        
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
            case "0":
                return 0

def menu_2():
    
    while True:
        
        
        print("\n\n=== MENU DE OPÇÕES ===")
        print("1 - Calcular Celsius para RØmer.")
        print("2 - Calcular RØmer para Celsius.")
        print("3 - Calcular Celsius para Newton.")
        print("4 - Calcular Newton para Celsius.")
        print("5 - Calcular Celsius para Delisle.")
        print("6 - Calcular Delisle para Celsius.")
        print("0 - voltar")
        
        op = input("Escolha uma opção: ")
        
        match op:
            case "1":
                c_para_r()
            case "2":
                r_para_c()
            case "3":
                c_para_n()
            case "4":
                n_para_c()    
            case "5":
                c_para_d()
            case "6":
                d_para_c()
            case "0":
                return 0 
            

def menu_3():
    
    while True:        
        
        
        print("\n\n=== MENU DE OPÇÕES ===")
        print("1 - Calcular Celsius para Réaumur.")
        print("2 - Calcular Réaumur para Celsius.")
        print("3 - Calcular Celsius para Rankine.")
        print("4 - Calcular Rankine para Celsius.")
        print("0 - voltar")

        op = input("Escolha uma opção: ")
        
        match op:
            
            case "1":
                c_para_r()
            case "2":
                r_para_c()
            case "3":
                c_para_ran()
            case "4":
                ran_para_c()    
            case "0":
                return 0
                

def menus():
    
    while True:
        
            
            
            print("\n\n=== MENU DE OPÇÕES ===")
            print("1 - Opções do menu 1")
            print("2 - Opções do menu 2")
            print("3 - Opções do menu 3")
            print("0 - Sair")

            op = input("Escolha uma opção: ")
            
            match op:
                case "1":
                    menu_1()
                case "2":
                    menu_2()
                case "3":
                    menu_3()
                case "0":
                    exit()
                case _:
                    print("Opção inválida. Escolha novamente.")



menus()
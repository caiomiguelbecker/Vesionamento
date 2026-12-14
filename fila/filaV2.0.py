# ==================================
# Fila com prioridade
# ==================================

print("--- Sistema de Fila ---")
fila = []
while True:
    print("\nObs: 1 - Sai o primerio da fila / 0 - Encerramos o sistema")
    chegou = input("Quem chegou agora?: ")
    
    if chegou == '1':
        if len(fila) == 0:
            print("A fila está vazia!!")
            continue
        del fila[0]
        if len(fila) == 0:
            print("A fila está vazia!!")
            continue
        print(f"Fila atual -> {fila}")
        continue   
    elif chegou == '0':
        exit()
        
    prioritario = input("Quem chegou agora tem Prioridade S/N: ")
    
    
    if prioritario == "S":
        fila.insert(0, chegou)
        print(f"Fila atual ->{fila}")
    elif prioritario == "N":
        fila.append(chegou)
        print(f"Fila atual ->{fila}")
    if prioritario not in ['S', 'N']:
        print("Valor inválido!!")
        continue
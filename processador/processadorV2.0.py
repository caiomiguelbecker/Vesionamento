clock = int(input("Digite o valor do clock: "))

jobs = []

while True: 
    jobs.append(int(input("Digite o tempo do JOB: ")))

    continuar = input("Deseja adicionar outro JOB? (s/n): ")

    if continuar.lower() != 's':
        break

vai = 1

while vai == 1:

    vai = 0
    numero = 1

    while numero <= len(jobs):
        restante = jobs[numero - 1]

        print(f"Executando o JOB {numero}, restam: {restante}")

        if jobs[numero-1] > 0:
            jobs[numero-1] -= clock
            vai = 1
 
        if jobs[numero-1] < 0:
            jobs[numero-1] = 0
            print(f"JOB {numero} concluído!\n")

        numero += 1


print("Todos os JOBs foram concluídos!")
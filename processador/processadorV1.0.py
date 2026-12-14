clock = float(input("Digite o valor do clock: "))
job1 = float(input("Digite o valor do primeiro JOB: "))
job2 = float(input("Digite o valor do segundo JOB: "))

while job1 > 0 or job2 > 0:

    if job1 > 0:
        job1 -= clock
        if job1 < 0:
            job1 = 0
        print("\nO primeiro JOB está sendo processado, restam: ", job1)

    if job2 > 0:
        job2 -= clock
        if job2 < 0:
            job2 = 0
        print("\nO segundo JOB está sendo processado, restam: ", job2)

print("\nTodos os JOBs foram concluídos!")
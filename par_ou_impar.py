def par_ou_impar():
    while True:
        a = int(input("Digite um número "))

        if a % 2 == 0:
            print(f"{a} é par")
        else:
            print(f"{a} é ímpar")
        
        continuar = input("Deseja analisar outro número? [S/N]")

        if continuar.lower() != "s":
            print("encerrando...")
            break

par_ou_impar()
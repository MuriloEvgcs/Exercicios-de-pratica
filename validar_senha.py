def psswd_validator():
    while True:
        pass_to_vld = input("Write a password and findout if is strong ")

        if len(pass_to_vld) < 8:
            print("A senha precisa de no mínimo 8 caracteres")
            continue
        
        simbol = False
        upper = False
        lower = False
        number = False

        for caracter in pass_to_vld:
            if caracter.isdigit():
                number = True
            elif caracter.isupper():
                upper = True
            elif caracter.islower():
                lower = True
            else:
                simbol = True
        
        if simbol and upper and lower and number:
            print("Your password is Strong")
        else:
            print("Your password is too weak")

        while True:
            Try_another = input("Do you want try another password?").lower()

            if Try_another == "y":
                break
            elif Try_another == "n":
                return
            else:
                print("Invalid option, type 'N' or 'Y'")

psswd_validator()
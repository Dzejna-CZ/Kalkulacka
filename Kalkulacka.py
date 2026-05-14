while True:
    print("Kalkulačka")
    print("Dostupný výběr operací: +, -, *, /")
    print("__________________________________")

    a = float(input("První číslo: "))
    b = float(input("Druhé číslo: "))

    operace = input("Zadejte operaci (+, -, *, /): ")

    if operace == "+":
        print("Výsledek sčítání:", a + b)
    elif operace == "-":
        print("Výsledek odčítání:", a - b)
    elif operace == "*":
        print("Výsledek násobení:", a * b)
    elif operace == "/":
        if b != 0:
            print("Výsledek dělení:", a / b)
        else:
            print("Nulou nelze dělit")
    else:
        print("Neexistující operace")
    
    pozadavek = input("Chceš vypočítat další příklad? ano/ne: ")

    if pozadavek.lower() != "ano":
            break

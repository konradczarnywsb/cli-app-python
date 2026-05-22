def calculator():
    print("KALKULATOR")
    num1 = float(input("PODAJ 1 LICZBE: "))
    num2 = float(input("PODAJ 2 LICZBE: "))
    operation = input("PODAJ OPERACJE +, -, *, /: ")
    
    if operation == "+":
        print(f"{num1} + {num2} = {num1 + num2}")
    elif operation == "-":
        print(f"{num1} - {num2} = {num1 - num2}")
    elif operation == "*":
        print(f"{num1} * {num2} = {num1 * num2}")
    elif operation == "/":
        print(f"{num1} / {num2} = {num1 / num2}")
    else:
        print("NIEPOPRAWNA OPERACJA")

def main():
    print("WYBIERZ PROGRAM")
    print("1. KALKULATOR")
    print("2. KONWERTER TEMPERATURY")
    print("3. SREDNIA OCEN")

    choice = input("WYBIERZ PROGRAM 1/2/3: ")

    if choice == "1":
        calculator()

main()

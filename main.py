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

def temp_converter():
    print("KONWERTER TEMPERATUR")
    conversion = input("WYBIERZ KIERUNEK KONWERSJI C/F: ")
    if conversion.upper() == "C":
        c = float(input("PODAJ TEMPERATURE W °C: "))
        f = c * 1.8 + 32
        print(c, "°C =", f, "°F")

    elif conversion.upper() == "F":
        f = float(input("PODAJ TEMPERATURE W °F: "))
        c = (f - 32) / 1.8
        print(f, "°F =", c, "°C")

    else:
        print("NIEPOPRAWNY WYBÓR!")

def main():
    print("WYBIERZ PROGRAM")
    print("1. KALKULATOR")
    print("2. KONWERTER TEMPERATURY")
    print("3. SREDNIA OCEN")

    choice = input("WYBIERZ PROGRAM 1/2/3: ")

    if choice == "1":
        calculator()
    elif choice == "2":
        temp_converter()

main()

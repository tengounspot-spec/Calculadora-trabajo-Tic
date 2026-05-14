def calculadora():
    print("Qué operación haras hoys?:")
    print("+. Suma")
    print("-. Resta")
    print("*. Multiplicación")
    print("/. División")

    # Digale a la persona que ponga unam operación
    operacion = input("Introduce el operador (+, -, *, /): ")

    try:
        num1 = float(input("Introduzca el primer número crack: "))
        num2 = float(input("Introduce el segundo número bro: "))

        # Realizar la operación
        if operacion == '+':
            resultado = num1 + num2
            print(f"Resultado: {num1} + {num2} = {resultado}")
        elif operacion == '-':
            resultado = num1 - num2
            print(f"Resultado: {num1} - {num2} = {resultado}")
        elif operacion == '*':
            resultado = num1 * num2
            print(f"Resultado: {num1} * {num2} = {resultado}")
        elif operacion == '/':
            # Si se llega a dividir entre cero...
            if num2 == 0:
                print("No se puede dividir entre 0 hermano")
            else:
                resultado = num1 / num2
                print(f"Resultado: {num1} / {num2} = {resultado}")
        else:
            print("La operación no vale")

    except ValueError:
        print("Introduce numero validos, que te he pillado")


# Llamar a la función
calculadora()

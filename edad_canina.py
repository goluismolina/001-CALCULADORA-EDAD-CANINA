print("Bienvenido a la calculadora de edad canina.")

while True:
    unidad = input("Ingrese A para M para mese")
    if unidad in ['A', 'M']:
        break
    else:
        print("Entrada inválida. Por favor, ingrese 'A' para años o 'M' para meses.")

edad_perro=int(input("Ingrese la edad de su perro: "))

if unidad=='M':
    edad_perro/=12

match edad_perro:
    case x if x < 0:
        print("La edad ingresada es inválida, ingrese un numero mayor a 0")
    case x if x <= 1:
        edad_humana=x*15
    case x if x <= 2:
        edad_humana=15+(x-1)*9
    case _:
        edad_humana=15+9+(edad_perro-2)*5

if edad_perro>0:
    print(f"La edad equivalente de su perro en años humanos es: {round(edad_humana,1)}")

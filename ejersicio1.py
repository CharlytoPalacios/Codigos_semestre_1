#Variables
opc = 0
ventas = 0
ventas_mayor_10000 = 0
ventas_menor_igual_10000 = 0
vendido = 0
acumulador_mayor = 0
acumulador_menor = 0
cantidad_ventas = 0
ventas_suma = 0
ventas_registradas = 0
#Promedios
promedio = 0
promedio_mayor = 0
promedio_menor = 0
#Generar un menu base
while (True):
    if opc !=3 :
        print("\n---VENTAS DE COMPRA---")
        print("[1] Ingresar ventas del producto")
        print("[2] Mostrar reporte")
        print("[3] Salida del programa")
        #Evaluar que no coloque letras en las opciones
        while(True):
            try:
                opc = int(input("¿Que opcion desea colocar?: "))
            except Exception:
                print("ERROR = No se puede colocar letras dentro del programa")
            #Evaluar que no pase los numeros del menu        
            if opc <= 0 or opc > 3:
                print("No se puede colocar un numero que no esta en el menu")
            else :
                break
    if opc == 1:
        #Pedir ventas que se deben registar:
        while(True):
            print("\n---MONTO DE VENTA---") 
            try:
                ventas_registradas = int(input("¿Cuantas compras quiere hacer hoy dia?: "))
            except ValueError:
                print("ERROR = No se puede colocar letras dentro del programa")
            #Condicionar despues del try para uno controlar el codigo
            if ventas_registradas <= 0 :
                print("No puede ingresar numeros negativos o un 0")
            else :
                break
            
            #Ciclo de repeticion para las ventas.
        for i in range(ventas_registradas):
            vendido +=1 
            while(True):
                try:
                    ventas = int(input("Ingrese el monto de su compra: $"))
                    #La idea es no evaluar dentro del try para que las condiciones se cumplan
                
                except ValueError:
                    print("ERROR = No se puede colocar letras dentro del programa")
                        
                if ventas <= 0 :
                    print("No puede ingresar numeros negativos o un 0")
                else :
                    #Acumuladores y contadores
                    ventas_suma+=ventas
                    if ventas > 10000:
                        ventas_mayor_10000 +=1
                        acumulador_mayor += ventas
                    if ventas <= 10000:
                        ventas_menor_igual_10000 +=1
                        acumulador_menor += ventas
                    break
                        
                
    if opc == 2:
        print("\n---MONTOS DE VENTAS Y COMPRAS---")
        #Por si el usuario solo ingresa un valor
        if ventas_registradas == 1:
            print(f"Solo hay un valor que es: ${ventas}")
        elif ventas_registradas == 0 :
            print("No haz comprado nada, deberias ir a comprar primero")
        else :
            #Colocar el calculo de valor de ventas
            print(f"Cantidad de las ventas mayores de $10.000 pesos : {ventas_mayor_10000}")
            print(f"Cantidad de las ventas menores o iguales a $10.000 pesos : {ventas_menor_igual_10000}")
            #Promedio total
            promedio = int(ventas_suma/ventas_registradas)
            print(f"Promedios de la ventas: {promedio}")
            #Promedio de ventas mayor
            if ventas_mayor_10000 > 0 :
                promedio_mayor = int(acumulador_mayor/ventas_mayor_10000)
                print(f"Promedios de la ventas mayores de $10.000 pesos: {promedio_mayor}")
            else :
                print("No se registraron ventas mayores a $10.000")
            #Promedio de ventas menores o iguales
            if ventas_menor_igual_10000 > 0 :
                promedio_menor = int(acumulador_menor/ventas_menor_igual_10000)
                print(f"Promedios de la ventas menores o iguales a $10.000 pesos: {promedio_menor}")
            else :
                print("No se registraron ventas menores a $10.000")
         
    if opc == 3:
         print("Saliendo del programa...")
         break
     
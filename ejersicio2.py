#Desarrolla un programa en Python que administre los registros de habitaciones recién disponibles en el Hotel Corporativo Internacional. El programa debe validar correctamente todos los datos ingresados. 
opc = 0
conteo_estandar = 0
conteo_ejecutivo = 0
tarifa_nocturna = 0
tarifa_estandar = 0
tarifa_ejecutivo = 0
cantidad_habitaciones = 0
#Interfaz del programa
print("\nBienvenido a nuestro sistema")
print("¡Bienvenido al sistema de hotel internacional!")
#Agregar el menu con las opciones de la manera requerida
while (True):
    if opc != 6:
        print("\n===MENU PRINCIPAL===")
        print("[1]<----Clasificacion y Funcionalidades Principal")
        print("[2]<----Cantidad de habitaciones")
        print("[3]<----Regristro por habitaciones")
        print("[4]<----Clasificacion de habitaciones")
        print("[5]<----Contadores automaticos")
        print("[6]<----Salir del programa")
        while (True):
            try:
                opc = int(input("Ingrese que opcion desea colocar: "))
            except ValueError:
                print("ERROR = No se puede ingresar letras al sistema.")
                continue
            if opc <= 0 or opc > 6:
                print("No estan las opciones dentro del sistema")
            break
    
    if opc == 1:
        #En la clasificacion suite ejecutiva,estandar y la nocturna
        print("\n---CLASIFICAR HABITACIONES---")
        while(True):
            #Ir clasificando cada habitacion
            try:
                tarifa_ejecutivo = int(input("Tarifas ejecutivas cuantas hay: "))
            except ValueError:
                print("No se pueden ingresar letras ni nada correspondientre a pesos chilenos")
            if tarifa_ejecutivo <= 0 :
                print("No puede ser un numero menor a 0")
                continue
            try:
                tarifa_estandar = int(input("Tarifas estandar cuantas hay: "))
            except ValueError:
                print("No se pueden ingresar letras ni nada correspondientre a pesos chilenos")
            if tarifa_estandar <= 0 :
                print("No puede ser un numero menor a 0")
                
            
            else:
                print("\n---HABITACIONES CLASIFICADAS---")
                print(f"La tarifa ejecutiva hay una cantidad de {tarifa_ejecutivo} espacios")
                print(f"La tarifa estandar hay una cantidad de {tarifa_estandar} espacios")
                break
    if opc == 2:
        print("\n---CANTIDAD DE HABITACIONES---")
        while (True):
            try:
                cantidad_habitaciones = int(input("Ingrese la cantidad de habitaciones que habran : "))
            except ValueError :
                print("No se pueden ingrsar letras al sistema")
            if cantidad_habitaciones <= 0 :
                print("¡Cantidad inválida! Ingresa un entero positivo para continuar.")
            else : 
                break
    
    if opc == 3:
        print("\n---CANTIDAD DE HABITACIONES---")
        while (True):
            caracteres = input("Ingrese el registro : ")
            #E  s para contar los epsacios que quedan
            caracteres_espacios = caracteres.count(' ')
            #Prohibe al usuario pasar si hay un espacio
            if caracteres_espacios > 0:
                print("No pueden haber espacios")
                continue
            #Si existen menos caracteres no puedes ingresar
            elif len(caracteres) < 6:
                print("No puede haber menos de 6 caracteres")
                continue
            #Se cumplio el numero
            else :
                print("¡Es correcto la habitacion ingresada!")
            
            #Contabilizar la tarifa nocturna
            try:
                tarifa_nocturna = int(input("Tarifa cuanto cuesta: $"))
            except ValueError:
                print("No se pueden ingresar letras ni nada correspondientre a pesos chilenos")
            if tarifa_nocturna <= 0 :
                print("Error tarifario! Ingresa un número entero positivo para la tarifa nocturna")
            if tarifa_nocturna > 9000 :
                 conteo_ejecutivo += 1

            if tarifa_nocturna <= 9000 :
                conteo_estandar += 1
            break
    if opc == 4:
        print("\n---CLASIFICACION HABITACIONES---")
        if tarifa_nocturna == 0 :
            print("No se ha ingresado ninguna habitacion")

        elif tarifa_nocturna > 9000 :
            print("Tienes el suiete ejecutivo")
           
        else  :
            print("Tienes la habitacion estandar")
            
    if opc == 5:
        print("\n---CONTADORES DE HABITACIONES---")
        print(f"El numero de tarifas ejecutivas son de: {tarifa_ejecutivo}")
        print(f"El numero de tarifas estandar son de: {tarifa_estandar}")
    
    if opc == 6:
        print("\n---SALIENDO DEL PROGRAMA---")
        print(f"¡El hotel cuenta con {conteo_ejecutivo} Suites Ejecutivas y {conteo_estandar} Habitaciones Estándar! ¡Check-in disponible!")
        break
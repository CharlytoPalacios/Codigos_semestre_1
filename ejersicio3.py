#Desearrollar un menu de opciones para registrar dias de gimnasio
#Variables
opc = 0
dias_registrado = 0
time_entrenamiento = 0
mas_minutos = 0
menos_minutos = 0
#Acumuladores
minutos_acumulados = 0
acumulador_menos = 0
acumulador_mas = 0
#Menu donde se regustrara cada informacion
while(True):
    if opc != 3 :
        print("\n---DIAS DEL GYM---")
        print("[1]<----Registro de dias de entrenamiento")
        print("[2]<----Ver resumen")
        print("[3]<----Salida del programa")
        while (True):
            try :
                opc = int(input("Ingrese la opcion la cual desea entrar : "))
            except ValueError :
                print("ERROR = No se puede ingresar algo que no sea numeros")
            if opc < 1 or opc > 3:
                print("El numero no esta dentro del rango de opciones")
            else :
                break
    if opc == 1 :
        print("\n---DIAS DE ENTRENAMIENTO---")
        #Aca se ingresas los dias registrados para poder evaluar los dias que se ingresem
        while (True):
            try :
                dias_registrado = int(input("Ingrese cuales dias quiere registrar : "))
            except ValueError :
                print("ERROR = No se puede ingresar algo que no sea numeros")
            if dias_registrado <= 0 :
                print("Debe haber al menos mas de un numero para poder registrarse ")
            else :
                break
        #Se evaluara los minutos entrenados
        for i in range(dias_registrado):
            while(True):
                try:
                    time_entrenamiento = int(input("Ingrese la cantidad de minutos que entreno: "))
                except ValueError :
                    print("ERROR = No se puede ingresar algo que no sea numeros")
                if time_entrenamiento <= 0 :
                    print("No puedes ingresar un numero que no sea entero")
                else :
                    #Contar los minutos
                    minutos_acumulados += time_entrenamiento
                    #Mas de 60 minutos o igual
                    if time_entrenamiento >= 60 :
                        mas_minutos += 1
                        acumulador_mas += time_entrenamiento
                    #Menos de 60 minutos
                    if time_entrenamiento < 60 :
                        menos_minutos += 1
                        acumulador_menos += time_entrenamiento
                    break
       
    
    if opc == 2 :
        print("\n---RESUMEN---")
        if dias_registrado == 0 :
           print("No haz ingresado ninguna informacion de los dias entrenados")
        else:
            print(f"Dias los cuales fuiste al dia gimnasio: {dias_registrado}")
            print(f"El tiempo entrenado es de {minutos_acumulados} minutos")
            #Promedio de dias y segundos
            promedio = minutos_acumulados/dias_registrado
            print(f"El promedio de tiempo y dias es de : {round(promedio)}")
            #Contadores de cuantas veces sucede
            print(f"Cuantas veces se hizo mas o giual de 60 minutos : {mas_minutos}")
            print(f"Cuantas veces se hizo menos de 60 minutos : {menos_minutos}")
    if opc == 3 :
        print("\n--SALIDA DEL PROGRAMA---")
        print("Saliendo del progama rutina de entrenamiento...")
        break
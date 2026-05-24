#Representacion de las notas con las calificaciones.
#Variables
opc = 0
notas_aprobadas = 0
notas_desaprobadas = 0
notas = 0
variedad_notas = 0
suma_notas = 0
nota_mayor = 0.0
nota_menor = 8.0
#Menu de las notas
while (True):
    if opc !=3 :
        print("\n---PROMEDIO DE NOTAS---")
        print("[1]<----Ingrese sus notas")
        print("[2]<----Resultados de las notas")
        print("[3]<----Salir del programa")
        #Evaluar la pregunta la opcion al usuario
        while (True):
            try :
                opc = int(input("Ingrese que opcion quiere colocar: "))
            
            except ValueError :
                print("ERROR = No se puede colocar letras solo numeros")
            if opc < 1 or opc > 3:
                print("El numero no esta dentro del rango de opciones")
            break

    if opc == 1:
        #Colocar la cantidad de notas que quiere colocar el usuario para ponerle un ciclo for
        while(True):
            print("\n---VALORES DE NOTAS---")
            try :
                variedad_notas = int(input("Ingrese cuantas notas quiere ingresar: "))

            except ValueError:
                print("ERROR = No se puede colocar letras solo numeros")
            if variedad_notas < 1 :
                print("No puede ser un valor menor a uno ")
            if variedad_notas >= 1:
                break
        #Con lo dado arriba el for intercepta el dato y preguntas las veces que se le pidio
        for i in range(variedad_notas) :
            while (True):
                try:
                    notas = float(input("¿Que notas vas a ingresar?: "))

                except ValueError:
                    print("ERROR = No se puede colocar letras solo numeros")
                if notas < 1.0 or notas >  7.0 :
                    print("No esta en el rango de notas del 1 al 7")
                else :
                    suma_notas += notas
                    break
            #Condiciones para evaluar lo pedido
            if notas >= 4.0:
                notas_aprobadas += 1
            
            if notas < 4.0:
                notas_desaprobadas += 1
        #Donde esta las notas mayores y menores
            if variedad_notas >=  2 :
                if notas > nota_mayor:
                    nota_mayor = notas
                if notas <  nota_menor :
                    nota_menor = notas
        

    #Aca se visualiza las notas
    if opc == 2:
        print("\n---Visualizacion de notas---")
        #Se evalua por si no han pasado por la opcion 1
        if variedad_notas == 0 :
            print("Aun no se ha registrado ninguna nota")
        else:
            print(f"Esta es la cantidad de notas aprobadas : {notas_aprobadas}")
        

        if variedad_notas == 0 :
            print("Aun no se ha registrado ninguna nota")
        else :    
            print(f"Esta es la cantidad de notas desaprobadas : {notas_desaprobadas}")    
    

        #Evluar si hay o no hay
        if variedad_notas == 0 :
            print("Aun no se ha registrado ninguna nota")
        else :
            print(f"Esta es la nota mayor : {nota_mayor}")
       
        #Evluar si hay o no hay
        if variedad_notas == 0 :
            print("Aun no se ha registrado ninguna nota")
        else :
            print(f"Esta es la nota menor : {nota_menor}") 
        

        #Calculo de promedio
        if notas == 0 :
            print("ERROR = Aun no se ha colocado ninguna nota")
        if variedad_notas >=2 :
            try :
                
                promedio = suma_notas/variedad_notas
                print(f"Este es el promedio de sus notas: {promedio:.1f}") 
            except ZeroDivisionError:
                print("ERROR = Aun no se ha colocado ninguna nota")
        elif variedad_notas == 1:
            print(f"Su unica nota es: {notas}")
        
    if opc == 3:
        print("\nSALIENDO DEL PROGRAMA...")
        break

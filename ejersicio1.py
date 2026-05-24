#programa en Python que permita gestionar un sistema simple de espacios de almacenamiento para un almacén industrial por medio de un menú de opciones. El programa debe comenzar con 60 espacios disponibles previamente cargados.
#Variables
opc = 0
espacio_disponible = 60
ocupar_espacios =  0
ocupasiones = 0
calculo_liberar = 0
calculo_ocupado = 0
total_ocupado = 0
total_liberado = 0
liberar_espacios = 0
#Interfaz del programa
print("\nBienvenido a nuestro sistema")
print("¡Bienvenido al sistema de gestión de espacios del Almacén Industrial!")
#Agregar el menu con las opciones de la manera requerida
while (True):
    if opc != 5:
        print("\n===MENU PRINCIPAL===")
        print("[1]<----Espacios definido")
        print("[2]<----Ocupacion de espacios")
        print("[3]<----Liberar espacios")
        print("[4]<----Historial de ocupaciones")
        print("[5]<----Salir del programa")
        while (True):
            try:
                opc = int(input("\nIngrese que opcion desea colocar: "))
            except ValueError:
                print("ERROR = No se puede ingresar letras al sistema.")
            if opc <= 0 or opc > 5:
                print("No estan las opciones dentro del sistema")
            else:
                break
       # Se define los espacios para que el usuario vea los espacios disponibles
        if opc == 1:
            print("\n---ESPACIOS DEFINIDOS---")
            espacio_disponible += total_ocupado
            espacio_disponible -= total_liberado
            print(f"Los espacios que hay actualmente son : {espacio_disponible} espacios")
            if espacio_disponible < 0 :
                print("Tus numeros son negativos, debes arreglar los espacios")
        #Aca el usuario le pides que ingrese el espacio que el usuaio quiera ingresar
        if opc == 2 :
            #Asignacion de ocupar
             print("\n---OCUPACION DEFINIDO---")
             while (True):
                try :
                    ocupar_espacios = int(input("Ingrese el espacio que desea abarcar : "))
                    
                except ValueError:
                    print("ERROR = No se pueden colocar letras u simbolos dentro del programa.")
                if ocupar_espacios <= 0:
                    print("No se puede colocar un valor 0 o menor")
                if ocupar_espacios > 60 :
                    print("No puede superar las 60 ocupaciones")
                else :
                    ocupasiones +=1
                    break
        if opc == 3 :
            #Se asigna el liberar espacio
            print("\n---LIBERAR ESPACIO---")
            while (True):
                try :
                    liberar_espacios = int(input("Ingrese el espacio que desea liberar : "))
                except ValueError:
                    print("ERROR = No se pueden colocar letras u simbolos dentro del programa.")
                if liberar_espacios <= 0:
                    print("No se puede colocar un valor 0 o menor")
                if liberar_espacios > 60 :
                    print("No puede superar las 60 ocupaciones")
                else :
                    break
        if opc == 4 :
            #Muestra de resultados
            print("\n---LIBERAR ESPACIO---")
            #Para avisarl al usuario que ya no le queda espacio para seguir usando el programa
            if espacio_disponible <= 0 or espacio_disponible > 60:
                print("No puede continuar haciendo cosas porque ya no queda espacio disponible")
            if espacio_disponible < 61 :
                print(f"Cantidad de ocupaciones durante la sesion : {ocupasiones}")
            #Que pasa si el programa aun sigue completo y entra antes a la opcion 4
            if espacio_disponible < 61 :
                #Calculo de disminuir el espacio
                total_ocupado += ocupar_espacios#Tener la suma de valores
                print(f"El espacio ocupado es de: {total_ocupado}")
            if espacio_disponible < 61 :
                #Calculo de disminuir espacio
                total_liberado += liberar_espacios #Tener la su ma de valores
                print(f"El espacio ocupado es de: {liberar_espacios}")
            
            
        if opc == 5:
            print("\n---SALIENDO DEL PROGRAMA---")
            print("Gracias por utilizar nuestro software, hasta la próxima")
            break
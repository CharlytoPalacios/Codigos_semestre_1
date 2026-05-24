#simule el control de consumo de agua de una vivienda mediante un menú con estas opciones
#Variables
opc = 0
meses_registro = 0
litros_gastados = 0
consumo_total = 0
superior_litros = 0
inferior_litros = 0
superior_suma = 0
inferior_suma = 0
#Estructura d emenu
while(True) :
    if opc != 3 :
        print("\n---MENSUALIDAD DEl AGUA---")
        print("[1]<----Registrar consumo mensual")
        print("[2]<----Muestra del informe")
        print("[3]<----Salir del programa")
        while(True):
            try :
                opc = int(input("Elija la opcion que desea ingresar: "))
            except ValueError :
                print("ERROR = No se pueden colocar letras ni algun simbolo")
            if opc <= 0 or opc > 3 :
                print("El numero ingresado no es correcto")
            else :
                break
    #La opcion uno sirve para definir los meses y el gasto del agua que hay
    if opc == 1 :
        print("\n---REGISTRAR CONSUMO DEL AGUA---")
        while(True) :
            try :
                meses_registro = int(input("Cuantos meses desea ingresar: "))
            except ValueError :
               print("ERROR = No se puede ingresar una letra o numero.")
            if meses_registro < 1 :
                print("No se puede ingresar un numero menos de 1")
            else :
                break
        for i in range(meses_registro) :
            while(True):
                try :
                    litros_gastados = int(input("Cuantos litros de agua uso: L"))
                except ValueError :
                    print("ERROR = No se puede ingresar una letra o numero.")
                if litros_gastados < 1 :
                    print("No se puede ingresar un numero menos de 1")
                else :
                    consumo_total += litros_gastados
                    if litros_gastados > 15000 :
                        superior_litros +=1
                        superior_suma += litros_gastados
                    if litros_gastados <= 15000 :
                        inferior_litros += 1
                        inferior_suma += litros_gastados

                    break

    if opc == 2 :
        print("\n---MUESTRA DEL INFORME---")
        if meses_registro == 0 :
            print("No se ha asignado ningun mes porfavor ingrese los datos al sistema")
        else :
            print(f"Los meses registrados son : {meses_registro}")
            print(f"El consumo del agua en total es de: {consumo_total}L")
            print(f"El numero que supero el limite de 15000 son : {superior_litros}")
            print(f"El numero que no supero el limite de 15000 son : {inferior_litros}")
    if opc == 3 :
        print("\n---SALIDA DEL PROGRAMA---")
        print("Iniciando cierre del programa...")
        break
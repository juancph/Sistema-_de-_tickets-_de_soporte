import os
from utils.validar_dato import validar_numero
from modules.ticket import Ticket

def menu():
    print("\n=============Sistema de Tickets=============")
    print("1. Crear ticket")
    print("2. Ver tickets")
    print("3. Cerrar ticket")
    print("4. Salir\n")

def main():
    os.system("clear")
    casos = []

    while True:
        os.system("clear")
        menu()
        op = validar_numero("Ingrese la opción que desea realizar: ", "La opción que ingresó no es válida: ")

        if op == 1:
            os.system("clear")
            t = Ticket(input("Nombre de usuario: "), input("Problema: "))
            casos.append(t)
            print("\n----Ticket creado----")
            t.mostrar_info()
            input("\nEnter para continuar")

        elif op == 2:
            os.system("clear")

            if len(casos) <= 0:
                print("No hay tickets registrados")
            else:
                print("\n----Lista de tickets----")
                for i in casos:
                    i.mostrar_info()
                    print()

            input("\nEnter para continuar")

        elif op == 3:
            os.system("clear")

            if len(casos) <= 0:
                print("No hay tickets registrados")
                input("\nEnter para continuar")
            else:
                ticket_id = validar_numero("Ingrese el ID del ticket a cerrar: ", "Ticket inválido: ")
                for i in casos:
                    if i.id == ticket_id:
                        i.cerrar()
                        print("\n----Ticket cerrado----")
                        i.mostrar_info()
                        input("\nEnter para continuar")
                        break
                else:
                    print("El ID ingresado no existe")
                    input("\nEnter para continuar")

        elif op == 4:
            break
    
if __name__ == "__main__":
    main()
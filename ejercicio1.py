import os,time
os.system("cls")
lista=[]
while True:
    print("""==========Menu==========
        1.Agregar estudiante
        2.Buscar estudiante
        3.Eliminar estudiante
        4.Actualizar estados
        5.Mostrar estudiantes
        6.salir""")
    opc=int(input("Ingrese una opción: "))
    if opc==1:
        print("Agregar Estudiante")
        time.sleep(1)
        os.system("cls")
        while True:
            nombre=input("Ingrese Nombre: ").title()
            if len==nombre== " ":
                print("Contiene espacios: ")
            else:
                print("Guardando")
                time.sleep(1)
                os.system("cls")
                break
        while True:
            edad=int(input("Ingrese edad: "))
            try:
                if len==edad== " ":
                    print("Contiene espacios")
                elif edad>=1 and edad<=90:
                    print("Guardadndo edad")
                    edad
                    time.sleep(1)
                    os.system("cls")
                    break
                elif edad==float:
                     print("Edad Invalida")
                else:
                    print("Edad invalida")
            except:
                print("Edad invalida")
        while True:
            nota=float(input("Ingrese la nota:"))
            try:
                if nota>=4.0 and nota<=7.0:
                    print("Aprobado")
                    time.sleep(1)
                    os.system("cls")
                    break
                else:
                    print("No aprobado")
                    time.sleep(1)
                    os.system("cls")
                    break
            except:
                print("Nota invalida")

    elif opc==2:
        print("Bucar estudiante")
        time.sleep(1)
        os.system("cls")
        buscar=input("Ingrese el nombre del estudiante que desea busacar:")
        print("Buscando.")
        time.sleep(0.8)
        print(". . ")
        time.sleep(1.4)
        print(". . . . . . .")
        print("No se a podido encontrar el alumno")
        time.sleep(2)
        os.system("cls")
    elif opc==3:
        print("Eliminar estudiante")
        time.sleep(1)
        os.system("cls")
        nombre.pop()
        print("Estudiante eliminado")
    elif opc==4:
        print("Actualizar estados")
        time.sleep(1)
        os.system("cls")
        
    elif opc==5:
        if nombre==" ":
             print("No hay datos aun. regrese al menu. y ingrese en la opcion 1")
        else:    
            print("Mostrar estudiantes")
            print("Estudiante: ",nombre)
            print("Edad: ",edad)
            print("Nota: ",nota)
            if nota>=4.0 and nota<=7.0:
                        print("Aprobado")
            else:
                        print("No aprobado")
        
    elif opc==6:
        print("Saliendo....")
        exit()
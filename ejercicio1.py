import os,time
os.system("cls")

lista=[]
def mostrar_menu(menu):
    print("""=====Menu=====
          1.Agregar estudiante
          2.Buscar estudiante
          3.Eliminar estudiante
          4.Actualizar estados
          5.Mostrar estudiantes
          6.salir""")

try:
    opc=int(input("seleccione una opción: "))
except:
    print("Opcion invalidad")

def opc(lista):
    opc=int
    if opc==1:
        print("Agregar Estudiante")
        while True:
            nombre=input("Ingrese Nombre: ")
            try:
                if len==nombre== " ":
                    print("Contiene espacios: ")
                else:
                    print("Guardando")
                    break
            except:
                print("Nombre invalido")
        while True:
            edad=int(input("Ingrese edad: "))
            try:
                if len==edad== " ":
                    print("Contiene espacios")
                elif edad>=1 and edad<=90:
                    print("Guardadndo edad")
                    time.sleep(1)
                    os.system("cls")
                    break
                else:
                    print("Edad invalida")
            except:
                print("Edad invalida")
        while True:
            nota=int(input("Ingrese la nota"))
            try:
                if nota>=1.0 and nota<=7.0:
                    print("Aprobado")
                    break
                else:
                    print("No aprobado")
                    break
            except:
                print("Nota invalida")
    elif opc==2:
        print("Bucar estudiante")
    elif opc==3:
        print("Eliminar estudiante")
    elif opc==4:
        print("Actualizar estados")
    elif opc==5:
        print("Mostrar estudiantes")
    elif opc==6:
        print("Saliendo....")
        exit()
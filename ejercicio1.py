import os,time
os.system("cls")
lista=[]
def opc(lista):
    opc=int
    if opc==1:
        print("Agregar Estudiante")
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

def mostrar_menu(menu):
    print("""=====Menu=====
          1.Agregar estudiante
          2.Buscar estudiante
          3.Eliminar estudiante
          4.Actualizar estados
          5.Mostrar estudiantes
          6.salir""")


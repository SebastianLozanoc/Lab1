from funciones import infus
from funciones import usuario
from funciones import paciente


inicio = int(input("ingrese\n 1. iniciar sesion\n 2. registrarse\n"))

if inicio== 1:
     
     id = (input("Ingrese su número de documento: "))
     ct = (input("Ingrese su contraseña: "))

     verificacion=(usuario(id,ct))

     if verificacion == True:
        print("sesión iniciada")

     else:
         print("el usuariario no existe")



else:
    
    file = open('Usuarios.txt','a')
    rol = input("Usted es paciente o médico: ")
    n = input("Ingrese su nombre: ")
    ln = input("Ingrese sus apellidos: ")
    id = input("Ingrese su número de documento: ")
    ct = input("Ingrese una contraseña: ")

    verificacion=(paciente(id))

    if verificacion == "El usuario ya existe":
        print(verificacion)
        
    else:
        print(infus(rol,n,ln,id,ct))

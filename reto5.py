from funciones import infus
from funciones import usuario
from funciones import paciente
from GCM import med
from GCM import gcm

inicio = int(input("ingrese\n 1. iniciar sesion\n 2. registrarse\n"))

if inicio== 1:
     
     id = (input("Ingrese su número de documento: "))
     ct = (input("Ingrese su contraseña: "))

     verificacion=(usuario(id,ct))

     if verificacion == True:

        print("Médicos disponibles: ")
        print(med())

        d=(input("ingrese el numero de identificacion del medico: "))
        f=(input("ingrese la fecha de la cita (DD/MM/AA): "))
        h=(input("ingrese la hora de la cita: "))

        print(gcm(id,d,f,h))

     else:
         print("documento o contraseña incorrrecta")



else:
    
    file = open('Usuarios.txt','a')
    rol = str(input("Usted es paciente o médico: "))
    n = str(input("Ingrese su nombre: "))
    ln = str(input("Ingrese sus apellidos: "))
    id = (input("Ingrese su número de documento: "))
    ct = (input("Ingrese una contraseña: "))

    verificacion=(paciente(id))

    if verificacion == "El usuario ya existe":
        print(verificacion)
        
    else:
        print(infus(rol,n,ln,id,ct))
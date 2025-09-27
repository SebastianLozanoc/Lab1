from funciones import infus
from funciones import paciente



file = open('Usuarios.txt','a')
rol= str(input("Usted es paciente o médico: "))
n= str(input("Ingrese su nombre: "))
ln= str(input("Ingrese sus apellidos: "))
id= (input("Ingrese su número de documento: "))
ct= input("Ingrese una contraseña: ")

verificacion=(paciente(id))

if verificacion == "El usuario ya existe":
    print(verificacion)
    
else:
    print(infus(rol,n,ln,id,ct))

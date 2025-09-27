from funciones import infus

file = open('Usuarios.txt','a')
rol= input("Usted es paciente o médico: ")
n= input("Ingrese su nombre: ")
ln= input("Ingrese sus apellidos: ")
id= input("Ingrese su número de documento: ")
ct= input("Ingrese una contraseña: ")

cadena_json=(infus(rol,n,ln,id,ct))

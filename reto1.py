
rol= input("Usted es paciente o médico: ")
n= input("Ingrese su nombre: ")
ln= input("Ingrese sus apellidos: ")
id= input("Ingrese su número de documento: ")
ct= input("Ingrese una contraseña: ")

informacionusuario= {
    "rol": rol,
    "Nombre": n,
    "Apellido": ln,
    "Documentos": id,

}
print(informacionusuario)
from json import dumps
from json import loads

def med():
    try:
     d = []
     with open("Usuarios.txt", "r") as file:
         usuarios=file.readlines()
         for i in usuarios:
            f=loads(i)
            if f["rol"] == "medico":
                d.append(f["n"]+" "+f["ln"]+" "+f["id"])

     return d
                
        
    except FileNotFoundError:
        print("se produjo un error")

def gcm(id,d,f,h):
    informacionusuario = {
        "paciente":id ,
        "medico":d ,
        "fecha":f ,
        "hora":h ,
    }

    with open("consutasmedica.txt", "a") as file:
        file.write(dumps(informacionusuario) + "\n")
        return "consulta agendada"
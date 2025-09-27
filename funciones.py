from json import dumps
from json import loads

def infus(rol,n,ln,id,ct):
    informacionusuario = {
        "rol": rol,
        "n": n,
        "ln": ln,
        "id": id,
        "ct": ct,
        "sesion": 0,
        
    }

    with open("Usuarios.txt", "a") as file:
        file.write(dumps(informacionusuario) + "\n")
        return "usuario registrado"
    
def paciente(id):
    
    try:
        with open("Usuarios.txt", "r") as file:
            usuarios=file.readlines()
            for i in usuarios:
                f=loads(i)
                if f["id"] == id:
                    return "El usuario ya existe"
                
        
    except FileNotFoundError:
        print("se produjo un error")

def usuario (id,ct):
    try:
        with open("Usuarios.txt","r") as file:
            usuarios=file.readlines()
            for i in range(len(usuarios)):
                usuario=loads(usuarios[i])
                if usuario['id'] == id and usuario['ct'] == ct:
                    usuario["sesion"] = 1
                    usuarios[i]=dumps(usuario)+"\n"
                    print(f"Bienvenido: {usuario['n']}")
                    with open("usuarios.txt", "w") as file:
                        for usuario in usuarios:
                            file.write(usuario)
                        return True
                
        return False
    
    except Exception as e:
        print(f"Error al verificar el usuario: {e}")
       
                
        
    except FileNotFoundError:
        print("se produjo un error")
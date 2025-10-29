class Usuario:
    def __init__(self,nombre,email,dni,user,password):
        self.nombre = nombre
        self.email = email
        self.dni = dni
        self.user = user 
        self.password = password

    def nombre_valido(self,nombre):
        if len.nombre > 1 or nombre.isdigit() == False:
            return True
        
    def dni_valido(self,dni):
        if dni.isdigit() and len.dni == 8:
            return True
        else:
            return False
    
    def usuario_valido(self,user):
        if len.user > 1 and user.isalpha(): 
            return True
        else:
            return False
        
    def contraseña_valida(self,password,min,mayus,num):
        min=False
        mayus=False
        num=False
        for i in (len(password)):
            if password[i]==password[i].upper():
                mayus=True
            if password[i]==password[i].lower():
                min=True
            if password[i]==password[i].isdigit():
                num=True
        if min == True and mayus == True and num == True:
            return True
        else:
            return False
        
    def email_valido(self,email):
        if len.email >= 1 and email.concat("@pioix.edu.ar") or email.concat("@gmail.com"):
            return True
        else:
            return False
        
    def registrarse(self,):
        nom=input("Ingrese su nombre: ")
        while self.nombre_valido(nom) == False:
            nom=input("Nombre invalido, ingrese su nombre nuevamente: ")
        ind=input("Ingrese su DNI: ")
        while self.dni_valido(ind) == False:
            ind=input("DNI invalido, ingrese su DNI nuevamente: ")
        em=input("Ingrese su email: ")
        while self.email_valido(em) == False:
            em=input("Email invalido, ingrese su email nuevamente: ")
        us=input("Ingrese su usuario: ")
        while self.usuario_valido(us) == False:
            us=input("Usuario invalido, ingrese su usuario nuevamente: ")
        pas=input("Ingrese su contraseña: ")
        while self.contraseña_valida(pas,min=True,mayus=True,num=True) == False:
            pas=input("Contraseña invalida, ingrese su contraseña nuevamente: ")
        print("Usuario registrado con exito")

    def iniciar_sesion(self,usuario,password):
        us=input("Ingrese su usuario: ")
        pas=input("Ingrese su contraseña: ")
        while us != usuario or pas != password:
            print("Usuario o contraseña incorrectos, intente nuevamente.")
            us=input("Ingrese su usuario: ")
            pas=input("Ingrese su contraseña: ")
        print("Inicio de sesion exitoso")
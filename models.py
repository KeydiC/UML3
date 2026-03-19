class Material:
    def __init__(self,id_mat,titulo,anio,disp,sede):
        self.id_material=id_mat
        self.titulo=titulo
        self.anio=anio
        self.disponible=disp
        self.sede=sede
        self.tipo="Material" 

class Libro(Material):
    def __init__(self,id_mat,titulo,anio,disp,sede,aut,isbn,gen):
        super().__init__(id_mat,titulo,anio,disp,sede)
        self.autor=aut
        self.isbn=isbn
        self.genero=gen
        self.tipo="Libro" 

class Manga(Material):
    def __init__(self,id_mat,titulo,anio,disp,sede,aut,vol,gen):
        super().__init__(id_mat,titulo,anio,disp,sede)
        self.autor=aut
        self.volumen=vol
        self.genero=gen
        self.tipo="Manga"

class Usuario:
    def __init__(self,id_u,nom,mail,lim):
        self.id_usuario=id_u
        self.nombre=nom
        self.correo=mail
        self.limite=lim
        self.lista_activa=[]
        self.bloqueado=False
        self.multa_total=0

class Bibliotecario:
    def __init__(self,nom):
        self.nombre=nom

    def gestionar_prestamo(self,user,mat,sede_local):
        if user.bloqueado==True:
            print("ACCESO DENEGADO: El usuario tiene una sancion activa")
        elif mat.sede!=sede_local:
            print(">ERROR: El material esta en otra sede")
        elif mat.disponible==False:
            print(">ERROR: Material no disponible")
        else:
            total=0
            for p in user.lista_activa:
                total=total+1
            if total<user.limite:
                f_ini,f_fin="18/03/2026","25/03/2026"
                nuevo=Prestamo("P-1",f_ini,f_fin,user,mat)
                user.lista_activa.append(nuevo)
                mat.disponible=False
                print(">PRESTAMO EXITOSO:",mat.titulo)
            else:
                print(">ERROR: Ya tienes muchos prestamos")

class Catalogo:
    def __init__(self,lista):
        self.materiales=lista
    def buscar_autor(self,nom_autor):
        print("\nRESULTADOS AUTOR:",nom_autor)
        result=False
        for m in self.materiales:
            if m.tipo=="Libro" or m.tipo=="Manga":
                if m.autor==nom_autor:
                    print("ID:",m.id_material,"| Titulo:",m.titulo,"| Sede:",m.sede)
                    print("   INFO:",m.anio,"|",m.genero)
                    result=True
        if result==False:print("Sin resultados")

    def buscar_titulo(self,nom_titulo):
        print("\nRESULTADOS TITULO:",nom_titulo)
        result=False
        for m in self.materiales:
            if m.titulo==nom_titulo:
                print("ID:",m.id_material,"| Titulo:",m.titulo,"| Sede:",m.sede)
                if m.tipo=="Libro" or m.tipo=="Manga":
                    print("   INFO: Autor:",m.autor,"| Genero:",m.genero,"| Año:",m.anio)
                result=True
        if result==False:
            print("Sin resultados")

class Prestamo:
    def __init__(self,id_p,inicio,fin,user,mat):
        self.id_prestamo=id_p
        self.fecha_inicio=inicio
        self.fecha_fin=fin
        self.usuario=user
        self.material=mat

class Penalizacion:
    def __init__(self,monto):
        self.monto=monto
    
    def aplicar(self,user):
        user.bloqueado=True
        user.multa_total=user.multa_total+self.monto
        print(">> USUARIO BLOQUEADO:",user.nombre)
        print(">> CARGO APLICADO: $",self.monto)
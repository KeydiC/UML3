from models import *

central="Sede Central"
norte="Sede Norte"

users=[
    Usuario("U1","Jax","jax@gmail.com",2),
    Usuario("U2","Pomni","pomni@gmail.com",3),
    Usuario("U3","Ragatha","ragatha@gmail.com",2),
    Usuario("U4","Caine","caine@gmail.com",5),
    Usuario("U5","Gangle","gangle@gmail.com",1),
    Usuario("U6","Kinger","k@gmail.com",4),
    Usuario("U7","Zooble","zooble@gmail.com",2),
    Usuario("U8","Bubble","bubble@gmail.com",3),
    Usuario("U9","Majo","majito@gmail.com",2),
    Usuario("U10","Rafa","rafa25@gmail.com",2)
]

l1=Libro("1","Harry Potter y la piedra filosofal",1997,True,central,"JK Rowling","978-01","Fantasia")
l2=Libro("2","Harry Potter y la camara secreta",1998,True,central,"JK Rowling","978-02","Fantasia")
l3=Libro("3","Harry Potter y el prisionero de Azkaban",1999,True,central,"JK Rowling","978-03","Fantasia")
l4=Libro("4","Harry Potter y el caliz de fuego",2000,True,central,"JK Rowling","978-04","Fantasia")
l5=Libro("5","Harry Potter y la orden del fenix",2003,True,central,"JK Rowling","978-05","Fantasia")
l6=Libro("6","Harry Potter y el misterio del principe",2005,True,central,"JK Rowling","978-06","Fantasia")
l7=Libro("7","Harry Potter y las reliquias de la muerte",2007,True,central,"JK Rowling","978-07","Fantasia")
m1=Manga("8","My Hero Academia",2014,True,central,"Horikoshi","Vol 1","Shonen")
m2=Manga("9","Hunter x Hunter",1998,True,central,"Togashi","Vol 1","Aventura")
l8=Libro("10","Don Quijote",1605,True,central,"Cervantes","978-08","Clasico")

materials=[l1,l2,l3,l4,l5,l6,l7,m1,m2,l8]
admin=Bibliotecario("Admin")
catalogo=Catalogo(materials)

while True:
    print("\n*******BIBLIOTECA******:",central)
    print("LISTA DE USUARIOS:")
    for i in users:
        est="ACTIVO"
        if i.bloqueado==True:
            est="BLOQUEADO"
        print("ID:",i.id_usuario,"|",i.nombre,"|",est)

    print("\n1.Buscar | 2.Prestar | 3.Perfil | 4.Sancionar y multa jej| 5.Transferir | 6.Salir")
    opc=input("Opcion: ")

    if opc=="1":
        m=input("buscar por Autor (A) o Titulo (T)?: ")
        if m=="A" or m=="a":
            catalogo.buscar_autor(input("Nombre del autor:p: "))
        elif m=="T" or m=="t":
            catalogo.buscar_titulo(input("Titulo completo: "))

    elif opc=="2":
        print("\nCATALOGO DISPONIBLE:")
        for m in materials:
            if m.disponible==True and m.sede==central:
                print("ID:",m.id_material,"|",m.titulo,"|Sede:",m.sede)
                if m.tipo=="Libro" or m.tipo=="Manga":
                    print("Autor:",m.autor,"|Genero:",m.genero,"|Año:",m.anio)
        
        id_user=input("\nID Usuario: ")
        id_mat=input("ID Material: ")
        
        user_opc=None 
        mat_opc=None
        for i in users:
            if i.id_usuario==id_user:
                user_opc=i
        for m in materials:
            if m.id_material==id_mat:
                mat_opc=m
            
        if user_opc!=None and mat_opc!=None:
            admin.gestionar_prestamo(user_opc,mat_opc,central)
        else:
            print(">> Error: No se encontro el ID")
    elif opc=="3":
        id_user=input("ID Usuario: ")
        for i in users:
            if i.id_usuario==id_user:
                print("\nPERFIL:",i.nombre)
                if i.bloqueado==True:
                    print("ESTADO: BLOQUEADO")
                    print("MULTA: $",i.multa_total)
                else:
                    print("ESTADO:Activo ^^")
                print("Libros actuales: ")
                for p in i.lista_activa:
                    print(p.material.titulo,"|Ubicacion:",p.material.sede)

    elif opc=="4":
        id_user=input("ID de usuario para sancionar JEJE: ")
        for i in users:
            if i.id_usuario==id_user:
                sancion=Penalizacion(200)
                sancion.aplicar(i)
    elif opc=="5":
        id_mat=input("ID del material: ")
        for m in materials:
            if m.id_material==id_mat:
                m.sede=norte
                print("TRANSFERENCIA EXITOSA A:",norte)
    elif opc=="6":
        break
    siono=input("\nVolver al menu?(s/n): ")
    if siono=="N" or siono=="n":
        break

print("\nArrivederci")
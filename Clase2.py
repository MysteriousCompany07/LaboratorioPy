#BIENVENIDA AL PROGRAMA
print("Bienvenido/a al programa de estados del ser humano")
print("Desarrollado por Manuela Mejía")
print("")

#INDICAMOS AL USUARIO QUE COLOQUE SU EDAD
edad = int(input("Digite su edad: "))
print("")

if (edad < 0):
    print("Usted es un feto")
elif (edad >=0 and edad <=1):
    print("Usted es un/a bebe")
elif (edad >=2 and edad <=10):
    print("Usted es un/a niño/a")
elif (edad >=12 and edad <=14):
    print("Usted es adolescente")
elif (edad >=15 and edad <=17):
    print("Usted es un/a joven")
elif (edad >=18 and edad <=25):
    print("Usted es un/a adulto/a joven")
elif (edad >=26 and edad <=39):
    print("Usted es un/a adulto/a mayor")
elif (edad >=40 and edad <=59):
    print("Usted es un/a adulto/a peliado/a")
elif (edad >=60 and edad <=84):
    print("Usted es un/a viejo/a")
elif (edad >=85 and edad <=100):
    print("Usted anda con Dios que sigue vivo/a")
else:
    print("Paseme la receta para vivir como usted")

#DESPEDIDA
print("----------------------------------------")
print("Gracias por utilizar mi software!")
print("Att. Manuela Mejia")
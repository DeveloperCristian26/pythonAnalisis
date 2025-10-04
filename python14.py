nombre = ""
edad = 0
opcion ="0"
while opcion != "3":
 print("**Bienvenido",nombre,"su edad es:",edad,"**")
 print("1.Ingrese  su nombre:")
 print("2.Ingrese su edad:")
 print("3.Salir")
 opcion = input("Ingrese una opcion:")
 if opcion == "1":
  nombre = input("Ingrese su nombre: ")
 if opcion == "2":
  edad = input("Ingrese su edad:")

print("su nombre es:", nombre, "y su edad es:",edad)
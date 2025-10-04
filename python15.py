#Controlar errores
try:
 precio = int(input("Digita un precio: "))
 print("precio:", precio)
except:
 #Manejar el error
 print("El precio debe ser un valor numerico")
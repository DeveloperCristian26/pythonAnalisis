# edad =18
# tiene_permiso = True
# puede_entrar = edad >= 18 and tiene_permiso
# print("puede entrar", puede_entrar )

edad = 20
contraseña_correcta = True

acceso_api = edad >= 18 & contraseña_correcta 
print ("¿Puede acceder?: ", acceso_api)
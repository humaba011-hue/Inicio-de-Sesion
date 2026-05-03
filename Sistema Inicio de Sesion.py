#Inputs para inicio de Sesión
while True : #creamos un bucle
    first_name = input("Cuál es tu nombre de usuario? ") #Aqui pedimos que escriba un usuario

    usuario_valido = "Humberto" #Ponemos el usuario correcto (el nuestro)
    if first_name == usuario_valido:
        print("Usuario correcto")
    else:
        print("Usuario incorrecto")
        continue #Hacemos valido solo el usuario correcto, si no, se reinicia
        
    password = input ("Cual es tu contraseña?") #Pedimos la contraseña
    contraseña_valida = "0612" #Hacemos valida una contraseña
    if password == contraseña_valida :
        print ("El usuario y la contraseña han sido correctos, inicio de sesion completado")
        break
    else :
        print ("Contraseña invalida, vuelvalo a intentar") #Hacemos que solo funcione la contraseña valida para continuar
     #Con esto, hemos echo un sistema de inicio de sesion
    
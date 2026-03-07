usuario_correcto = "yinn"
contraseña_correcta = "12345"

#Veriables de control
intentos_maximos=3
intentos_realizados=0
acceso_concedido=False

#paso 3:
print("===Login Sesion===")

print(f"tienes {intentos_maximos} intentos disponibles")

while intentos_realizados < intentos_maximos and not acceso_concedido:
    intentos_restantes = intentos_maximos-intentos_realizados
    print (f"\n Intento {intentos_restantes} intentos disponibles")

    #Solicitar datos
    usuario = input("Usuario: ")
    contraseña = input("Contraseña: ")

    #Paso 5 Validar campos vacios
    if usuario == "" or contraseña == "":
        print ("ERROR DE AUTENTIFICACION: Los campos no pueden estar vacios")
        intentos_realizados = intentos_realizados + 1
        continue
    #Paso 6: Validar credenciales
    if usuario == usuario_correcto and contraseña == contraseña_correcta:
        print("ACCESO PERMITIDO: Credenciales correctas")
        acceso_concedido = True
    else:
        print("El usuario o contraseña no son correctos")
        intentos_realizados = intentos_realizados + 1

if not acceso_concedido:
    print("Acceso bloqueado: Has agotado tus 3 intentos")
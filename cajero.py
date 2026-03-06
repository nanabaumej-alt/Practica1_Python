#6 de marzo del 2026
#Cajero automatico el cual nos de el menor numero de billetes llegando a el numero exacto

#paso 1: crear un inventario inicial de 10 billetes para cada de

billetes_1000 = 10
billetes_500 = 10
billetes_200 = 10
billetes_100 = 10
billetes_50 = 10

#Paso 2: Crear variables de los billetes que se entregan

entregar_1000= 0
entregar_500= 0
entregar_200= 0
entregar_100= 0
entregar_50= 0

#Paso 3: Mensaje inicial y solicitud del monto 
print("===Cajero Automatico===")

monto = int (input("Ingrese el monto que va a retirar: "))
monto_original = monto

#Paso 4:Verifiva que el monto sea multiplo de 50
if monto % 50 !=0:
    print("ERROR: El monto debe ser multiplo de 50")
else:
    #Paso 5: Calcular billetes de mayor a menor denominación
    #Calcular billetes de 1000
    if monto>=1000:
        necesarios = monto//1000
        if necesarios <= billetes_1000:
            entregar_1000 = necesarios
            monto= monto - (entregar_1000*1000)
        else:
            entregar_1000 = billetes_1000
            monto = monto - (entregar_1000 * 1000)

     #Calcular billetes de 500

    if monto>=500:
        necesarios = monto//500
        if necesarios <= billetes_500:
            entregar_500 = necesarios
            monto= monto - (entregar_500*500)
        else:
            entregar_500 = billetes_500
            monto = monto - (entregar_500 * 500)

     #Calcular billetes de 200

    if monto>=200:
        necesarios = monto//200
        if necesarios <= billetes_200:
            entregar_200 = necesarios
            monto= monto - (entregar_200*200)
        else:
            entregar_200 = billetes_200
            monto = monto - (entregar_200 * 200)

     #Calcular billetes de 100

    if monto>=100:
        necesarios = monto//100
        if necesarios <= billetes_100:
            entregar_100 = necesarios
            monto= monto - (entregar_100*100)
        else:
            entregar_100 = billetes_100
            monto = monto - (entregar_100 * 100)

     #Calcular billetes de 50

    if monto>=50:
        necesarios = monto //50
        if necesarios <= billetes_50:
            entregar_50 = necesarios
            monto= monto - (entregar_50*50)
        else:
            entregar_50 = billetes_50
            monto = monto - (entregar_50 * 50)

#Paso 6:Verificar si se pudo entredar el monto

    if monto==0:
        #Actualizar billetes
        billetes_1000=billetes_1000-entregar_1000
        billetes_500=billetes_500-entregar_500
        billetes_200=billetes_200-entregar_200
        billetes_100=billetes_100-entregar_100
        billetes_50=billetes_50-entregar_50

        #Mostrar Resultado
        print(f"\n == Retiro exitoso: ${monto_original}")
        print(f"Entregar billetes de 1000: ${entregar_1000}")
        print(f"Entregar billetes de 500: ${entregar_500}")
        print(f"Entregar billetes de 200: ${entregar_200}")
        print(f"Entregar billetes de 100: ${entregar_100}")
        print(f"Entregar billetes de 50: ${entregar_50}")
        print(f"Total billetes:  {entregar_1000+entregar_500+entregar_200+entregar_100+entregar_50}")


    else:
        print("ERROR: no hay combinacion suficiente de billetes")    

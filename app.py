import os
os.system("cls")

DESCUENTO_NINO = 0.50      #Para menores de 12 años
DESCUENTO_ADULTO_MAYOR = 0.30  #Para 60 años o más
DESCUENTO_MARTES = 0.20
RECARGO_FIN_SEMANA = 0.15
IVA = 0.19

bandera_numerica = False
bandera_dia = False
try:
    nom_cliente = str(input("Ingrese su nombre:\n"))
    edad_cliente = int(input("Ingrese su edad:\n"))
    cant_entradas = int(input("Ingrese cantidad de entradas deseadas:\n"))
    precio = float(input("Ingrese precio de entrada\n"))
    dia = input("Ingrese el dia de funcion\n").lower()
    
    if edad_cliente > 0 and cant_entradas > 0 and precio > 0:
        bandera_numerica = True
    if dia >= "miercoles" and dia != "jueves":
        bandera_dia = True
        
    if bandera_dia and bandera_numerica:
        monto_provisorio = precio * cant_entradas
        if edad_cliente < 12:
            monto_descuento = monto_provisorio * DESCUENTO_NINO
            tipo_cliente = "niño(a)"
        elif edad_cliente >= 60:
            monto_descuento = monto_provisorio * DESCUENTO_ADULTO_MAYOR
            tipo_cliente = "adulto(a) mayor"
        else:
            monto_descuento = 0
        monto_neto = monto_provisorio - monto_descuento
        if dia == "martes":
            descuento_dia = monto_neto * DESCUENTO_MARTES
            monto_neto_prov = monto_neto - descuento_dia
        elif dia == "sabado" or dia == "domingo":
            monto_recargo = monto_neto * RECARGO_FIN_SEMANA
            monto_neto_prov = monto_neto + monto_recargo
        else:
            monto_dscto_dia = 0
            monto_neto_prov = monto_neto + monto_dscto_dia
            
        monto_iva = monto_neto_prov * IVA
        monto_final = monto_neto_prov + monto_iva
        mont_2_decimales = round(monto_final, 2)
        
        if mont_2_decimales == 10000:
            clasificacion = "Compra economica"
        elif mont_2_decimales > 10000 and mont_2_decimales <= 30000:
            clasificacion = "Compra normal"
        else:
            clasificacion = "Compra alta"
        os.system("cls")
        print(f"Nombre: {nom_cliente} ")
        print(f"Edad: {edad_cliente}")
        print(f"Tipo cliente {tipo_cliente}")
        print(f"Total a pagar: ${mont_2_decimales}")
        print(f"Clasificacion: {clasificacion}")
    else:
        print("Uno de tus datos son incorrectos, intentalo nuevamente")
except:
    print("Valor ingresado debe ser numerico")
#Ejercicios casa

def ejer1():
    respuesta = ""
    for i in range(1,61):
        suma = 0
        digito = [int(d) for d in str(i)]
        for e in digito:
            suma += e
        if i % 2  == 0 and suma % 3 == 0:
            respuesta = "par y div entre tres"
        elif i%2 == 0 and not suma % 3 == 0:
            respuesta = "solo par"
        else:
            respuesta = "solo tres"        
        print(respuesta)   

# ejer1()



def ejer2():
    cuenta = float(input("Introduce el gasto total: "))
    cuenta_val = validar_num(cuenta)
    descuento = int(input("Introduce un % para añadir el descuento: "))        
    cuenta_descuento = descuento_funct(cuenta_val,descuento)
    print(f"La cuenta con el descuento es: {cuenta_descuento}")




def descuento_funct(cuenta,descuento):        
    calcular_descuento = (cuenta * descuento) / 100
    print(f"--Descuento aplicado: {calcular_descuento}")
    return cuenta - calcular_descuento

def validar_num(num):
    if num <= 0 :
        print("Introduce un número válido")
        valido = False
        while valido == False:
            num_val = int(input("Introduce: "))
            if not num_val <= 0:
                valido = True
    return num_val            

# ejer2()

def ejer3():
    poblacion = int(input("Introduce la población: "))
    if poblacion <= 0:
        poblacion = validar_num(poblacion)
    porcentaje = float(input("Introduce el porcentaje de crecimiento: "))/100

    for i in range (1,5):
        pob_final = poblacion * (1 + porcentaje)**i
        print(f"La población al final del {i} año es en total: {pob_final}")


ejer3()

def ejer4():
    

#Ejercicio 1

def ejer_01():
    a,b = 0,1
    for i in range(50):
        print (a)
        a,b = b, a+b


ejer_01()
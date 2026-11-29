def ejer_01 ():
    bien = False

    while bien == False:
        nota = int(input("introduce una nota"))
        if nota >= 0 and nota <= 10:
            bien = True

    if nota < 5 :
        print("Suspenso");
    elif nota >=5 and nota < 7:
        print("Notable")
    else:
        print("Sobresaliente")    

    

# ejer_01()
def verificar_numero(num):
    if num >= 0:
        return num
    else:
        print("introduce un número válido")
        


def ejer_02():
    numero = int(input("Introduce un número"))
    num = verificar_numero(numero)
    lista = []
    suma = 0
    cont_par= 0
    cont_imp = 0
    if num is not None:
        for i in range(11):
            resultado = num * i
            lista.append(resultado)

        for nume in lista:
            suma += nume
            print(f"{nume}") 
            if not nume % 2 == 0:
                print("impar")
                cont_par += 1
            else:
                print("par")
                cont_imp += 1

        print(f"{suma} Pares: {cont_par} Impares: {cont_imp}")

# ejer_02()

def ejer_03():
    numero = int(input("introduce un numero"))
    suma = recursiva(numero)
    print(f"{suma}")


def recursiva(n):    
    if n == 1:
        return 1
    else:
        return n + recursiva(n - 1)

# ejer_03()    

def ejer_04():
    numero = int(input("introduce un numero"))
    rep = int(input("introduce su potencia"))
    potencia = pot(numero, rep)
    print(f"{potencia}")

def pot(n,r):
    if r == 1:
        return n
    else:
        return n * pot(n,r-1)    

ejer_04()
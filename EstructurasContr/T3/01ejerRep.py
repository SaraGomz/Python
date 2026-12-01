print ("Ejercicio 1")

def ejer1():
    for i in range(1 , 101):
        if i % 3 == 0 and i % 5 == 0:
            print ("fizz buzz")
        else:    
            if i % 3 == 0:
                print ("fizz")
            elif i % 5 == 0:
                print ("buzz")
            else:    
                print (f"{i}")
    return ""


#ejer1()


print ("Ejercicio 2")

letras = str(input("Introduce las letras: "))
palabra = str(input("Introduce la palabra: "))

def ejer2(letras, palabra):
    anagrama = True

    if letras == palabra:
        anagrama = False

    for letra in letras:
        veces_aparece_letra = letras.count(letra)
        veces_aparece_letra_palabra = palabra.count(letra)

        if not (veces_aparece_letra == veces_aparece_letra_palabra):
            anagrama = False


    return anagrama
anagram = ejer2(letras,palabra)  

def es_anagrama(anagram):
    if anagram:
        print("Es un anagrama")
    else: 
        print("No es un anagrama")    

es_anagrama(anagram)

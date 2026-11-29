def calculadora_interactiva():
  # Solicitamos los números al usuario y convertimos la entrada a float
  # para admitir tanto números enteros como decimales.
    
    primer_numero = float(input("Introduce el primer número: "))
    segundo_numero = float(input("Introduce el segundo número: "))

  # Cálculo de las operaciones aritméticas básicas
    suma = primer_numero + segundo_numero
    resta = primer_numero - segundo_numero
    multiplicacion = primer_numero * segundo_numero

  # Mostramos los resultados utilizando f-strings
    print(" RESULTADOS DE LAS OPERACIONES")
    print(f"• Suma:          {primer_numero} + {segundo_numero} = {suma}")
    print(f"• Resta:         {primer_numero} - {segundo_numero} = {resta}")
    print(f"• Multiplicación: {primer_numero} * {segundo_numero} = {multiplicacion}")

    # Control de la división por cero para evitar fallos de ejecución
    if segundo_numero != 0:
      division = primer_numero / segundo_numero
      print(f"• División:      {primer_numero} / {segundo_numero} = {division}")
    else:
      print(f"• División:      {primer_numero} / {segundo_numero} = Indefinida")


# Punto de entrada principal del script
if __name__ == "__main__":
  calculadora_interactiva()
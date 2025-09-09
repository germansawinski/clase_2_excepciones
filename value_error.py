#Intentamos la división de dos números
try:

#Le pedimos al usuario que ingrese dos valores
    num1 = int (input("Por favor, ingrese un número:" ))
    num2 = int (input("Por favor, ingrese un segundo número:"))
    division = num1 / num2

#si el segundo numero es cero    
except ZeroDivisionError:
    print ("Error, no se puede dividir por cero")
#si alguno de las variables es string
except ValueError:
    print ("Error, caracter no válido. ")
#si se ejecuta el try    
else:
    print (f"El resultado es {division}")

#el evento sucede con o sin error    
finally:
    print ("Evento finalizado")
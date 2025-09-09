#Le pedimos al usuario que ingrese dos "valores"
num1 = (input("Por favor, ingrese un número: "))
num2 = (input ("Por favor, ingrese otro número: "))

#si alguno de los dos valores contienen digitos los convertimos a entero
if num1.isdigit ():
        numero1 = int (num1)
else:
        numero1 = num1
if num2.isdigit ():
    numero2 = int (num2)
else:
        numero2 = num2
       
#Intentamos la suma de un número y una cadena
try:
    def suma (numero1, numero2):
        return numero1 + numero2
        
    resultado = suma (numero1, numero2)
except TypeError:
    print ("Error! no se pueden sumar números y cadenas")
    
else: 
    print(f"El resultado de la suma es {resultado}")

finally:
    print ("Fin del programa. Gracias")
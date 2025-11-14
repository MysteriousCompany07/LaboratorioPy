def clasificar():
    while True:
        try:
            
            numero = float(input("Ingrese un número: "))
            break
        except ValueError:
            print("Error: Solo se permiten números. Intente de nuevo.")
    
    # Clasificación por signo
    if numero < 0:
        signo = "Negativo"

    elif numero > 0:
        signo = "Positivo"
    else: 
        signo = "Cero"
    
    #Comprobar si es decimal: el resto de dividir por 1 debe ser mayor a 0
    if numero % 1 != 0:
        tipo = "Decimal."
    else:
        tipo = "Entero"
        
    print(f"Usted digitó el número {numero}.")
    print(f"Este número es {signo} ")
    print(f"Y es de tipo {tipo}.")

clasificar()
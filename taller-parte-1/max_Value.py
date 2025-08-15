# utilizo una funcion lamnda se guido de la funcion de max() seguido de una operacion ternaria 
Max_two_value = lambda a, b : max(a, b) if a != b  else "valores iguales"
maxValue = Max_two_value(10,10)
print(maxValue)
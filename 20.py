# Definir una funció invertir() que calculi la inversa d’una cadena. Ex: invertir(“Soc del Ramis”) hauria de tornar la cadena “simaR led coS”.

def invertir(a):
    # Prec Donada una cadena de caràcters
    # Post: Ens retorna la inversa de la cadena
    return a[::-1]

# Programa principal
c = input("")
print(invertir(c))
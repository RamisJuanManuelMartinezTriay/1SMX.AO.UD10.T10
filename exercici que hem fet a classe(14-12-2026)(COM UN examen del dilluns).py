def gran(x,y,z):
    if x>y and x>z:
        return x
    else:
        if y>z:
            return y
        else:
            return z

# Programa principal
a = int(input("Intro un número: "))
b = int(input("Intro el segón número: "))
c = int(input("Intro el tercer número: "))
print("El major de {}, {} i {} és {}".format(a, b, c, gran(a,b,c)))

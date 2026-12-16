def llegir_llista():
    # Precondició d'entrada (necessites cualque variable que entri): -
    # Post: Retorna una llista d'enters fins intro
    # Aquests comentaris faciliten compartir la programació i entendre-la
    l=list()
    e="a"
    while e!="":
        e = input("")
        if e!="":
            l.append(int(e))
    return l


def sumar_llista(l):
    # Prec: Li passem una llista d'enters
    # Post: Retorna la suma dels elements de la llista
    suma=0
    for e in l:
        suma = suma +e
    return suma

def multiplicar_llista(l):
    # Prec: Li passem una llista d'enters
    # Post: Retorna la suma dels elements de la llista
    multiplicacio=1 # Ha de ser 1, si fos zero SEMPRE seria 0 el resultat. Té a veure amb matemàtiques (òbviament)
    for e in l:
        multiplicacio = multiplicacio*e
    return multiplicacio

# Programa principal

le = llegir_llista()
sum = sumar_llista(le)
mul = multiplicar_llista(le)
print(le)
print("La suma de la llista {} és {} i la multiplicació és {}".format(le, sum, mul))
"""
Definir una funció superposicio() que agafi dues llistes i retorni vertader si hi ha un element en comú, en cas contrari, que retorni fals.
"""

def llegir_llista():
    # Prect: -
    # Post: Retorna una llsita d'enters fins intro
    l=list()
    e="a"
    while e!="":
        e=input("")
        if e!="":
            l.append(int(e))
    return l

def superposicio(l1, l2)
    # Prec: Donades dues llistes de números
    # Post: Retorna True si hi ha com a mínim un element en comú
    for e in l1:
        if e in l2:
            return True
        else:
            return False

# Programa principal
l1 = llegir_llista()
l2 = llegir_llista()
if superposicio(l1,l2):
    print("Tenen elements en comú")
else:
    print("No tenen cap element en comú")

# FER UN ALTRE EXERCICI PERÒ EN COMPTES DE NOMBRES ENTERS, CADENES DE CARÀCTERS.
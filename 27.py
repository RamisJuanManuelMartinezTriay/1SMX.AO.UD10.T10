"""
Definir una funció paraula_mes_llarga() que donada una llista de paraules, retorni la que té més caràcters.
Ex: paraula_mes_llarga([“Hola”, “Ramis”, “IES”, “Paraula”]), ens retorni Paraula.
"""

def llegir_llista():
    # Prec: -
    # Post: Retorna una llista d'enters fins intro
    l=list()
    e="a"
    while e!="":
        e = input("")
        if e!="":
            l.append(e)
    return l
def paraula_mes_llarga(l):
    # Prec: Donada una llista
    # Post: Retorna la parula més llarga
    ll = list()
    llarga = ""
    for e in l:
        if len(e)>len(llarga):
            llarga = e
    return e
# Programa principal
l = llegir_llista()
print("{}".format(paraula_mes_llarga(l)))

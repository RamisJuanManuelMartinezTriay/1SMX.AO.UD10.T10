"""
Definir una funció es_palindrom() que retorni vertader si li passem un palíndrom i fals en cas contrari.
Un palíndrom és una paraula que s’escriu igual d’esquerra a dreta i de dreta a esquerra.
Per exemple: radar, ara, civic, rallar, tapat, simis, refer, …
"""

def es_palindrom(paraula):
    if paraula == paraula[::-1]:
        return True
    else:
        return False


# Programa principal
paraula = input("")
print(es_palindrom(paraula))
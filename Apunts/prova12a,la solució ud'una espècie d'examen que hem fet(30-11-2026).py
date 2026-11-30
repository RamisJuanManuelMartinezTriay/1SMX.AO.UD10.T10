
"""
# Lo que vaig fer inicialment
y = list()
for i in range(10):
    y.append(int(input("Número: "))) # Introduir deu elements escrivint-los

r = list()
for i,e in enumerate(y):
    if count(i)==2: # si hi ha dues coincidències
        r.append(i)
print(r)
"""
# Imprimir només els números que es repeteixen

l = list()
for _ in range(10):
    l.append(int(input("Nombre: ")))
r = list()
for i,e in enumerate(l):
    if l.count(e)>1 and e not in r:
        r.append(e)
print("l: ", l)
print("r: ", r)
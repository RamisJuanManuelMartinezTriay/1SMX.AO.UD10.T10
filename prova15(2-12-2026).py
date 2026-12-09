# 1. Llegir llista 10 números
# 2. Cercar els que són senars i crearem una nova llista amb els senars
# 3. Imprimir 2 llistes 

llista = []
for i in range(10):
    llista.append(int(input("Introdueix un número: ")))

senars = []
for i in llista:
    if i % 2 ==1:
        senars.append(i)

print("Llista total: ",llista)
print("Llista de senars: ",senars)

"""
Substituir for per while
1. Llegir llista de 10 números
2. Imprimir els números mentre siguin menors de
10, llavors ens aturem

Lo millor és emprar un for, no while, es pot fer amb while, però no seria programació adequada
"""
l = list()
i=0
while i<10:
    l.append(int(input("Nombre: ")))
    i = i +1
i = 0
while l[i]<10:
    print(l[i])
    i = i +1
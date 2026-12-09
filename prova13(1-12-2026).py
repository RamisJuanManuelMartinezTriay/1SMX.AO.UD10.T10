

"""
a = (1, 2, 3, [4, 5, 6])
a[3][1]="a"
print(a)
x, y, z, e = a
print("x= {}, y={}, z={}, e={}".format(x,y,z,e))
b = (2,2, 3, 4, 4, 4)
print(b.count(4))
print(b.index(4),4)
"""
# Açò és una tupla? O cadena?
a = (1, 2, 3, [4, 5, 6])
print(a.count(3) )
print(a.index(3))


# Conjunts: els elements no es poden repetir i hi són o no hi són. No té índex perquè no estan ordenats
a = [1, 1, 3, 4, 5, 6, 7]
b = set(a)
c = {1, 3, 4, 6, 7, 8}
d= b|c

if len(a)==len(b):
    print("No té elements repetits")
else:
    print("Té elements repetits")
    # El professor diu que açò és un típic exercici que sortirà a les olimpiades. I si saps molt de Python es simplifiquen aquestes coses.
if 4 in b:
    print("El conjunt té l'element 4")

nou = set()
for i in range(11):
    nou.add(i) # Append és per llistes. Fer-ho de manera estricte
print(a)
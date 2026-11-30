# y = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11]

"""
print(y.count(7))
print(y.sort())
print(y[::-1])
y.reverse()
print(y)
"""



"""
y = list()
for i in range(10):
    y.append(int(input("Número: "))) # Introduir deu elements escrivint-los

r = list()
for i in range(0,len(y),2):
    r.append(abs(y[i]-y[i+1]))
print(r)

sumap, sumas = 0
"""


""" 
for i,e in enumerate(y):
    if e%2==1:
        sumas = sumas + e
    else:
        sumap=sumap+e

if sumap in y:
    y.remove(sumap)
if sumas in y:
    y.remove(sumas)

print("print y: ", y)
"""



for i,e in enumerate(y):
    if i%2==1:
        sumas = sumas + e
    else:
        sumap=sumap+e

print("La suma dels parells és {} i dels senars és {}".format(suma))



"""
for i in range(10):
    if y[i]%2==0 and y[i]!=6: # SI ÉS PARELLS i diferent de 6 (és a dir, no vull que imprimeixi 6). SI VOLGUESSIM QUE FOSSIN SENARS FER %2==1
        if 6 not in y:
            print(y[i]) # crec que no funciona lo de que no surti 6
    print(y[i])
for e in y:
    print(e)
for i in range(len(y)):
    print(y[i])

for i,e in enumerate(y):
    print("índex {}, valor {}".format(i,e))
"""

"""
# En vez d'append podem emprar extend per afegir varis elements 

l = list()
l.append(3)
l.extend([1, 3, 5]) # Pot afegir varis elements alhora
print("IMPRESIÓ DE l: ", l)

m = list()
m.extend([2, 4, 6])

x = l*3 # Concatenar és unir dues llistes, com fer una suma l+m

l.insert(2,20) # Insert és per insertar un element a la posició que jo vulgui de la llista
l[len(l)-2:]=[4,4] #len es length (longitud). DEL ÚLTIMO MENOS DOS ME LOS CAMBIAS TODOS ESO ES LO QUE HACE con los valores que quiero

print("IMPRESIÓ DE l: ", l)

# enrecordar-me d'anar revisant el docujment d'apunts de Python

x = [1, 2, 3, 4, 5]
del x[0] # elimina element 0
print(x)
x.remove(5) # element 5
print(x)
x.pop() # es darrer
print(x)
x.pop(1) # element a la posició 1
print(x)
"""
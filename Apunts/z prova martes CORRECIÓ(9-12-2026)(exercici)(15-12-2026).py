# Llegir un número
# Llegir n-paraules
# Calcular la longitud de cada paraula i imprimir juntant amb les parules
# Calcular quants són senars i quants parells (de longituds) i imprimir-los
# Calcular quines paraules tenen la vocal 'a' i imprimir-los
# Calcular si hi ha qualque paraula repetida i imprimir-les
# Llegir un número

n = list(input(''))
l = list()
for _ in range(n):
    l.append(input(''))
ll = list()
for e in l:
    aux = len(e)
    ll.append(aux)
    print("La paraula {} té una longitud de {}".format(e,aux))

# Calcular quants són senars i quants són parells
for e in ll:
    if e%2==0:
      nparells=nparells+1
    else:
      nsenars=nsenars+1
print("Hi ha {} parells i {} senars".format(nparells,nsenars))

for e in l:
    if 'a' in e:
        print(e)
c = set(l)
if len(l)==len(c):
    print("No hi ha cap paraula repetida")
else:
    lr=list()
    for e in l:
        if l.count(e)>1 and e not in lr:
            lr.append(e)
print(lr)
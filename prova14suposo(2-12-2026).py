A = ["H", "O", "L", "A"] # Llista

b = A[:-1] # Lleva sa primera lletra

c = A[::-1] # Inverteix l'ordre

d = A[1:2] # Açò són posicions. 

f = A[0:3] # Comencen per 0 i si fas 0:3 no agafarà el 3, només el 0, 1 i 2

print("b = ",b)

print("c = ",c)

print("d = ",d)

print("f = ",f)

g = set(A) # Conjunt, no hi pot haver elements
if len(A) == len(g):
    pass
else:
    pass

C1 = {1,2,3,4}  # Conjunt, no hi pot haver elements
C2 = {2,6,8,10}
C3 = C1|C2 
print(C3)# => {1,2,3,4,6,8,10}
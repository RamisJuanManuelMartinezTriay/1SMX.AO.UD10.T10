# Llegir un número
# Llegir n-paraules
# Calcular la longitud de cada paraula i imprimir juntant amb les parules
# Calcular quants són senars i quants parells (de longituds) i imprimir-los
# Calcular quines paraules tenen la vocal 'a' i imprimir-los
# Calcular si hi ha qualque paraula repetida i imprimir-les
# Llegir un número
n = int(input("Nombre paraules: "))

paraules = []
for i in range(n):
  paraula = input(f"Paraula {i + 1}: ") # Demanar paraules
  paraules.append(paraula)

#------------------------------------------

parells = 0
senars = 0

print("Longitud de cada paraula")
for paraula in paraules:
  longitud = len(paraula)
  print(f"{paraula}: {longitud}") # la f permet strings entre cometes

  if longitud % 2 == 0:
    parells += 1
  else:
    senars += 1

print("Longituds parelles: ", parells)
print("Longituds senars: ", senars)

#------------------------------------------

# Quines tenen vocal a

amb_a = []
for paraula in paraules:
  if "a" in paraula:
    amb_a.append(paraula)

print("Paraules amb la vocal 'a':", amb_a)

repetides = []
for paraula in paraules:
  if paraules.count(paraula) > 1 and paraula not in repetides:
    repetides.append(paraula)

# Si hi ha qualque repetida

if len(repetides) > 0:
  print("Paraules repetides:", repetides)
else:
  print("No hi ha cap paraula repetida.")
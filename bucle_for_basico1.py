# 1. Básico:
print("1. Básico\n")

for i in range(0,101):
    print(i)

# 2. Múltiples de 2:
print("\n2. Múltiples de 2\n")

for i in range(1,51):
    if i % 2 == 0:
        print(i)

# 3. Contando Vanilla Ice:
print("\n3. Contando Vanilla Ice\n")

for i in range(1,101):
    if i % 5 == 0:
        print("ice ice")
    if i % 10 == 0:
        print("baby")

# 4. Wow. Número gigante a la vista:
print("\n4. Wow. Número gigante a la vista\n")

sum = 0
for i in range(0, 500001):
    if i % 2 == 0:
        sum = sum + i

print(sum)

# 5. Regrésemame al 3:
print("\n 5. Regrésame al 3\n")

i=2024
print(i)
while i >= 0:
    i = i-3
    if i <= 0 :
        break
    print(i)

# 6. Contador dinámico:
print("\n 6. Contador dinámico\n")

numInicial = 3
numFinal = 10
multiplo = 2

for i in range(numInicial, numFinal+1):
    if i % multiplo == 0:
        print(i)
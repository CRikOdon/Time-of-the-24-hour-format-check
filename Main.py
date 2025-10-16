from itertools import permutations

#usando ciclos for anidados
'''x_1 = (input("introduce el primer número"))
x_2 = (input("introduce el segundo número"))
x_3 = (input("introduce el tercer número"))
x_4 = (input("introduce el cuarto número"))

lista_nums = [x_1,x_2,x_3,x_4]
lista_formatos=[]

num_Actual1 = 0
num_Actual1_str=""
num_Actual2 = 0
num_Actual2_str=""


for n in range (0,4):
    for m in range (0,4):
        if n == m or int((lista_nums[n])+(lista_nums[m]))>59:
            continue

        for h1 in range (0,4):
            if h1==m or h1==n: continue
            for h2 in range (0,4):
                if h2==h1 or h2==m or h2==n or int((lista_nums[h1])+(lista_nums[h2]))>23:
                    continue
                hora_a_comparar= (lista_nums[h1]) + (lista_nums[h2]) +":"+ (lista_nums[n]) + (lista_nums[m])
                if hora_a_comparar not in lista_formatos: lista_formatos.append(hora_a_comparar)


print("lista de horas válidas")
for x in range(0, (len(lista_formatos))):
        print(lista_formatos[x])'''


#Implementación usando permutations de itertools
# Solicitar los 4 dígitos como enteros
x_1 = int(input("Introduce el primer número: "))
x_2 = int(input("Introduce el segundo número: "))
x_3 = int(input("Introduce el tercer número: "))
x_4 = int(input("Introduce el cuarto número: "))

# Guardar en una lista
digitos = [x_1, x_2, x_3, x_4]

horas_validas = set() #un set no admite duplicados

# Recrorriendo todas las permutaciones, se validan solo las que se apeguen al formato 24 horas
for p in permutations(digitos):
    hora = p[0] * 10 + p[1]
    minuto = p[2] * 10 + p[3]

    if 0 <= hora <= 23 and 0 <= minuto <= 59:
        horas_validas.add(f"{hora:02d}:{minuto:02d}")

#}#Resultados
if horas_validas:
    print("Horas válidas:")
    for hora in sorted(horas_validas):
        print(hora)
else:
    print("No hay horas válidas con los dígitos dados.")
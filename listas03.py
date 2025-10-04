#metodo append
frutas = ["mango","pera","sandia"];
print(frutas);
frutas.append("papaya");
print(frutas)

# metodo inserts
frutas.insert(1,"naranja");
print(frutas)

#metodo remove
frutas.remove("pera");
print(frutas)

#metodo pop
frutas.pop()
print(frutas)

# metodo del
del frutas[0] 
print(frutas)

# metodo cleank
frutas.clear()
print(frutas)

frutas.insert(4,"aguacate")

print(frutas)

longitud = len(frutas)
print("longitud: ", longitud)

notas=[4.5,3.5,2.5]
sumar = sum(notas)
print(sumar)
promedio = sumar / len(notas)

notas=[3.5,4.1,2.7]
sumar = sum(notas)
print(sumar)
promedio = sumar / len(notas)
print("promedio: ", round(promedio,2))

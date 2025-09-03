print("Ingrese una frase")
oracion = input("")

palabras = oracion.split()

print("lista de palabras: ", palabras)

for palabra in palabras:
    print(palabra.upper())

print("Buscar palabra repetida: ")
word = input("")
print("Esta", palabras.count(word), "veces en la oración")

print("¿Qué palabra quieres reemplazar?:")
vieja = input("")
print("Palabra nueva:")
nueva = input("")
oracion2 = oracion.replace(vieja, nueva)
print("La nueva oración es:", oracion2)
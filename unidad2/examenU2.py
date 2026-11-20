#Creacion de matriz de 3x3
matriz=[
[1, 2, 3],
[4, 5, 6],
[7, 8, 9]
]

def suma (matriz, indice):
    if indice == 3:
        return 0
    else:
        return matriz [indice][indice] + suma (matriz, indice + 1)
print( "La suma de la diagonal principal es: ", suma(matriz, 0))


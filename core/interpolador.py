def interpolar(x, x1, x2, y1, y2):

    return y1 + ((x - x1) / (x2 - x1)) * (y2 - y1)


def encontrar_intervalo(tabla, propiedad, valor):

    datos = sorted(tabla["datos"], key=lambda fila: fila[propiedad])

    for i in range(len(datos) - 1):

        inferior = datos[i]
        superior = datos[i + 1]

        v1 = inferior[propiedad]
        v2 = superior[propiedad]

        if v1 <= valor <= v2:

            return inferior, superior

    return None, None


def interpolar_fila(tabla, propiedad, valor):

    fila1, fila2 = encontrar_intervalo(tabla, propiedad, valor)

    if not fila1:
        return None

    resultado = {}

    x1 = fila1[propiedad]
    x2 = fila2[propiedad]

    for columna in tabla["columnas"]:

        y1 = fila1[columna]
        y2 = fila2[columna]

        resultado[columna] = interpolar(valor, x1, x2, y1, y2)

    return resultado

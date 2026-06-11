from rich.table import Table
from rich.console import Console

console = Console()


def mostrar_resultado(resultado):

    tabla = Table(title="Resultado")

    tabla.add_column("Propiedad")
    tabla.add_column("Valor")

    for propiedad, valor in resultado.items():

        tabla.add_row(propiedad, str(round(valor, 6)))

    console.print(tabla)

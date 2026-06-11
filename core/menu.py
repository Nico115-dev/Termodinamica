from rich.console import Console

console = Console()


def menu_principal():

    console.print()

    console.print("[bold cyan]INTERPOLADOR TERMODINÁMICO[/]")

    print("1. Interpolar")
    print("2. Ver tablas")
    print("3. Salir")

    return input("\nSeleccione: ")

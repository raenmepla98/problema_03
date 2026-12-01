"""
Calcula la cantidad que debe solicitarse para cada artículo,
comparando el stock actual con el stock mínimo requerido.
"""

# Cada fila contiene:
# [Código, Nombre, Stock actual, Stock mínimo requerido]
INVENTARIO = [
    ["A001", "Cuaderno", 12, 10],
    ["A002", "Lápiz", 4, 15],
    ["A003", "Borrador", 8, 8],
    ["A004", "Marcador", 3, 9],
    ["A005", "Regla", 6, 10],
]

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0

def generar_informe(inventario):
    """Muestra el nombre de cada artículo y la cantidad por solicitar."""
    print("INFORME DE REPOSICIÓN DE INVENTARIO")
    print("-" * 48)
    print(f"{'Artículo':<20}{'Cantidad por solicitar':>25}")
    print("-" * 48)

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20}{cantidad:>25}")

def main():
    """Ejecuta el informe de reposición."""
    generar_informe(INVENTARIO)

if __name__ == "__main__":
    main()
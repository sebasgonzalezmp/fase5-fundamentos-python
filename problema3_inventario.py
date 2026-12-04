# Curso: Fundamentos de Programación (213022) - UNAD
# Fase 5 - Evaluación Final POA | Problema 3: Control de Inventario

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Evalúa el stock de un artículo y determina cuántas unidades
    exactas se deben solicitar para alcanzar el mínimo requerido.
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir


def generar_reporte_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario, calcula el reabastecimiento
    de cada producto y muestra el informe final en consola.
    """
    print("=" * 55)
    print("       REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Llamada a la función que aplica la lógica de negocio
        unidades_a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"Producto: {nombre} ({codigo})")
        print(f"  - Stock actual: {stock_actual} | Stock mínimo: {stock_minimo}")
        print(f"  - Cantidad exacta a solicitar: {unidades_a_pedir} unidades")
        print("-" * 55)


# Matriz con 5 artículos: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["ART-01", "Teclado Mecánico RGB", 4, 10],
    ["ART-02", "Mouse Inalámbrico", 15, 12],
    ["ART-03", "Monitor 24 Pulgadas", 2, 6],
    ["ART-04", "Diadema Gamer USB", 8, 8],
    ["ART-05", "Base Refrigerante Laptop", 1, 5]
]

# Ejecución del programa
generar_reporte_inventario(inventario)
print("=== REPORTE DE INVENTARIO ===")
for producto in range(1, 9):
    stock = int(input(f"Ingrese el stock del producto {producto}: "))
    if stock < 10:
        print("ALERTA: Reponer stock")
    else:
        print("Stock suficiente")

# Ejercicio 2: Temperaturas
# Almacena las temperaturas de una ciudad durante 10 días y determina:
# - Temperatura más alta y más baja
# - Promedio de temperaturas
# - Cuántos días estuvieron por encima de 30°C

def temperaturas():
    temperaturas = []
    n = 10

    print("=== Registro de Temperaturas (10 días) ===\n")

    # Entrada: Registrar temperatura de cada día
    for i in range(1, n + 1):
        while True:
            try:
                temp = float(input(f"Ingrese la temperatura del día {i} (°C): "))
                temperaturas.append(temp)
                break
            except ValueError:
                print("Por favor ingrese un número válido.")

    # Proceso: Calcular estadísticas
    temp_max = max(temperaturas)
    temp_min = min(temperaturas)
    promedio = sum(temperaturas) / n
    dias_sobre_30 = sum(1 for t in temperaturas if t > 30)

    # Salida: Mostrar resultados
    print("\n=== Resultados ===")
    print(f"Temperatura más alta:          {temp_max:.1f}°C")
    print(f"Temperatura más baja:          {temp_min:.1f}°C")
    print(f"Promedio de temperaturas:      {promedio:.1f}°C")
    print(f"Días por encima de 30°C:       {dias_sobre_30}")

temperaturas()
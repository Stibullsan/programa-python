def clasificar_jornada(total_horas):
    """
    Clasifica la jornada laboral según el total de horas semanales.
    - Si es mayor a 40: "Sobretiempo"
    - Si no excede el umbral: "Horario estándar"
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"
def procesar_horas_equipo(matriz):
    """
    Procesa la matriz de recursos, calcula el total de horas semanales 
    y muestra los resultados formateados en pantalla.
    """
    print("=" * 60)
    print(f"{'REPORTE DE HORAS LABORALES SEMANALES':^60}")
    print("=" * 60)
    print(f"{'Nombre del Recurso':<20} | {'Total Horas':<12} | {'Clasificación'}")
    print("-" * 60)  
    for fila in matriz:
        nombre = fila[0]
        # Sumamos los elementos de la fila desde el índice 1 hasta el 5 (Lunes a Viernes)
        total_horas = sum(fila[1:])
        
        # Obtenemos la clasificación usando la función modular
        clasificacion = clasificar_jornada(total_horas)
        
        # Mostramos los resultados de forma ordenada
        print(f"{nombre:<20} | {total_horas:<12} | {clasificacion}") 
    print("=" * 60)
# 1. Creación de la matriz con 4 recursos y sus horas (Lunes a Viernes)
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_recursos = [
    ["Carlos Pérez", 8, 8, 9, 8, 8],     # Total: 41 horas -> Sobretiempo
    ["Ana Gómez", 8, 8, 8, 8, 8],        # Total: 40 horas -> Horario estándar
    ["Luis Rodríguez", 7, 7, 7, 7, 7],   # Total: 35 horas -> Horario estándar
    ["María Torres", 9, 9, 9, 9, 9]      # Total: 45 horas -> Sobretiempo
]
# 2. Ejecución del programa principal
if __name__ == "__main__":
    procesar_horas_equipo(matriz_recursos)
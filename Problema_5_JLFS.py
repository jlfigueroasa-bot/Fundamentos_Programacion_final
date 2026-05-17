# Nombre del estudiante: [Juan Lorenzo Figueroa Sanabria
# Grupo: 338
# Programa: Ingeniería Electrónica
# Código Fuente: Autoría Propia 

def clasificar_jornada(nombre, horas_semana):
    """
    Función para calcular el total de horas y clasificar la jornada.
    Retorna una lista con [Nombre, Total, Clasificación]
    """
    total_horas = sum(horas_semana)
    
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
        
    return [nombre, total_horas, clasificacion]

def ejecutar_sistema_horas():
    # Matriz inicial: [Nombre, Lun, Mar, Mie, Jue, Vie]
    # Se incluyen 4 recursos como pide la guía
    matriz_trabajo = [
        ["Juan Lopez", 8, 9, 8, 10, 8],
        ["Maria Garcia", 8, 8, 8, 8, 7],
        ["Pedro Perez", 10, 10, 9, 10, 10],
        ["Ana Martinez", 6, 6, 8, 7, 8]
    ]
    
    print("="*50)
    print(f"{'RECURSO':<15} | {'TOTAL HORAS':<12} | {'JORNADA'}")
    print("-" * 50)
    
    # Recorrido de la matriz
    for fila in matriz_trabajo:
        nombre = fila[0]
        horas_diarias = fila[1:] # Slicing para tomar solo los números
        
        # Llamado al módulo solicitado
        resultado = clasificar_jornada(nombre, horas_diarias)
        
        # Mostrando resultados
        print(f"{resultado[0]:<15} | {resultado[1]:<12} | {resultado[2]}")

if __name__ == "__main__":
    ejecutar_sistema_horas()
import random
import statistics
import math
from funciones import (
    createPopulationSin, evaluatePopulationSin,
    createPopulationZ, evaluatePopulationZ
)

#  Operadores Genéticos 
def selection(evaluated):
    return evaluated[0][0], evaluated[1][0]

def crossover(parent1, parent2):
    if isinstance(parent1, tuple):
        x1, y1 = parent1
        x2, y2 = parent2
        return ((x1 + x2) / 2, (y1 + y2) / 2)
    else:
        return (parent1 + parent2) / 2

def mutate(individual, rate):
    if isinstance(individual, tuple):
        x, y = individual
        x += random.uniform(-rate, rate)
        y += random.uniform(-rate, rate)
        return (max(-10, min(10, x)), max(-10, min(10, y)))
    else:
        new_val = individual + random.uniform(-rate, rate)
        return max(-10, min(10, new_val))


# Algoritmo Genético 
def genetic_algorithm(func="sin", pop_size=10, diff_threshold=0.05, max_iter=500, mutation_rate=1):
    if func == "sin":
        createPopulation = createPopulationSin
        evaluatePopulation = evaluatePopulationSin
        label = "Función Sinusoidal"
    else:
        createPopulation = createPopulationZ
        evaluatePopulation = evaluatePopulationZ
        label = "Terreno Ondulante"

    population = createPopulation(pop_size)
    evaluated = evaluatePopulation(population)
    best_fitness = evaluated[0][1]

    print(f"\n *** {label} ***")
    print(f"Generación 0 → Mejor fitness: {best_fitness:.6f}")

    for generation in range(1, max_iter + 1):
        parent1, parent2 = selection(evaluated)
        new_population = [parent1, parent2]

        while len(new_population) < pop_size:
            child = crossover(parent1, parent2)
            child = mutate(child, mutation_rate)
            new_population.append(child)

        evaluated = evaluatePopulation(new_population)
        fitness_values = [f for _, f in evaluated]

        best = max(fitness_values)
        median = statistics.median(fitness_values)
        minimum = min(fitness_values)

        print(f"Gen {generation} → Máx: {best:.4f}, Mediana: {median:.4f}, Mín: {minimum:.4f}")

        if abs(best - best_fitness) < diff_threshold:
            print("Convergencia alcanzada.")
            break

        best_fitness = best

    best_individual = evaluated[0][0]
    print("\nRESULTADO FINAL")
    print(f"Mejor individuo: {best_individual}")
    print(f"Valor máximo: {best_fitness:.6f}")
    print("-----------------------------------")


# Ejecución Principal 
def main():
    print("Seleccione la función a optimizar:")
    print("1. Función Sinusoidal (y = sin²(x)/x)")
    print("2. Terreno Ondulante (z = 20 + x - 10cos(2πx) + y - 10cos(2πy))")
    option = input("Opción (1 o 2): ") or "1"

    # Solicita los parámetros al usuario con valores por defecto
    pop_size = int(input("Tamaño de la población (por defecto 10): ") or 10)
    diff_threshold = float(input("Umbral de diferencia (por defecto 0.05): ") or 0.05)
    max_iter = int(input("Número máximo de iteraciones (por defecto 500): ") or 500)
    mutation_rate = float(input("Variabilidad de la mutación (por defecto 1): ") or 1)

    if option == "1":
        genetic_algorithm("sin", pop_size, diff_threshold, max_iter, mutation_rate)
    else:
        genetic_algorithm("z", pop_size, diff_threshold, max_iter, mutation_rate)


main()

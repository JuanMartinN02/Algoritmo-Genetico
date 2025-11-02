import math
import random

# Función 1: Sinusoidal 
def createIndividualSin():
    return random.uniform(-10, 10)

def fitnessSin(individual):
    if individual == 0:
        return 0
    return (math.sin(individual) ** 2) / individual

def createPopulationSin(size):
    return [createIndividualSin() for _ in range(size)]

def evaluatePopulationSin(population):
    evaluated = [(ind, fitnessSin(ind)) for ind in population]
    evaluated.sort(key=lambda x: x[1], reverse=True)
    return evaluated


# Función 2: Terreno Ondulante 
def createIndividualZ():
    return (random.uniform(-10, 10), random.uniform(-10, 10))

def fitnessZ(individual):
    x, y = individual
    z = 20 + x - 10 * math.cos(2 * math.pi * x) + y - 10 * math.cos(2 * math.pi * y)
    return z

def createPopulationZ(size):
    return [createIndividualZ() for _ in range(size)]

def evaluatePopulationZ(population):
    evaluated = [(ind, fitnessZ(ind)) for ind in population]
    evaluated.sort(key=lambda x: x[1], reverse=True)
    return evaluated
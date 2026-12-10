
import random

# 1. Initialize Parameters
POP_SIZE = 30
NUM_CITIES = 5
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.1
GENERATIONS = 100

# Distance between cities
DISTANCE = [
    [0, 10, 15, 20, 25],
    [10, 0, 35, 25, 17],
    [15, 35, 0, 30, 20],
    [20, 25, 30, 0, 12],
    [25, 17, 20, 12, 0]
]

# 2. Create a Chromosome
# Each gene represents a city
def create_chromosome():
    return random.sample(range(NUM_CITIES), NUM_CITIES)

# 3. Create Initial Population
def create_population():
    return [create_chromosome() for _ in range(POP_SIZE)]

# 4. Calculate Total Route Distance
def route_distance(chromosome):
    total = 0

    for i in range(NUM_CITIES):
        city1 = chromosome[i]
        city2 = chromosome[(i + 1) % NUM_CITIES]
        total += DISTANCE[city1][city2]

    return total

# 5. Calculate Fitness
# Shorter distance means higher fitness
def fitness_function(chromosome):
    return 1 / route_distance(chromosome)

# 6. Selection
def selection(population):
    i, j = random.sample(range(POP_SIZE), 2)

    if fitness_function(population[i]) > fitness_function(population[j]):
        return population[i][:]

    return population[j][:]

# 7. Ordered Crossover
def crossover(parent1, parent2):

    if random.random() < CROSSOVER_RATE:

        start, end = sorted(
            random.sample(range(NUM_CITIES), 2)
        )

        child = [-1] * NUM_CITIES
        child[start:end] = parent1[start:end]

        remaining = [x for x in parent2 if x not in child]

        j = 0
        for i in range(NUM_CITIES):
            if child[i] == -1:
                child[i] = remaining[j]
                j += 1

        return child

    return parent1[:]

# 8. Mutation
# Swap two cities
def mutate(chromosome):

    chromosome = chromosome[:]

    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(NUM_CITIES), 2)
        chromosome[i], chromosome[j] = chromosome[j], chromosome[i]

    return chromosome

# 9. Main Genetic Expression Algorithm
def gea_algorithm():

    population = create_population()

    best_solution = min(population, key=route_distance)[:]
    best_cost = route_distance(best_solution)

    # 10. Repeat Optimization
    for generation in range(GENERATIONS):

        population.sort(key=route_distance)

        # Elitism
        next_population = [population[0][:]]

        while len(next_population) < POP_SIZE:

            parent1 = selection(population)
            parent2 = selection(population)

            child = crossover(parent1, parent2)
            child = mutate(child)

            next_population.append(child)

        population = next_population

        current_best = min(population, key=route_distance)
        current_cost = route_distance(current_best)

        if current_cost < best_cost:
            best_solution = current_best[:]
            best_cost = current_cost

        # 11. Display Results
        print(
            f"Loop {generation + 1}: "
            f"Minimum Route Distance = {best_cost}"
        )

    # Display Optimized Route
    cities = ["A", "B", "C", "D", "E"]

    print("\nOPTIMIZED TRAVELLING ROUTE")

    for city in best_solution:
        print(cities[city], end=" -> ")

    print(cities[best_solution[0]])

    print("\nMinimum Route Distance:", best_cost)

    return best_solution

# 12. Execute
if __name__ == "__main__":
    random.seed(42)
    gea_algorithm()

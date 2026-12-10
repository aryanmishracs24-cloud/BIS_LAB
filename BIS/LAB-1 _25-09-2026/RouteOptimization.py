
import random

# 1. Initialize Parameters
POP_SIZE = 30
GENE_LENGTH = 5
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.05
GENERATIONS = 100

# Distance between five locations
DISTANCE = [
    [0, 10, 15, 20, 25],
    [10, 0, 35, 25, 17],
    [15, 35, 0, 30, 20],
    [20, 25, 30, 0, 12],
    [25, 17, 20, 12, 0]
]

# 2. Create a Chromosome
# Each gene represents one delivery location
def create_chromosome():
    return random.sample(range(GENE_LENGTH), GENE_LENGTH)

# 3. Create Initial Population
def create_population():
    return [create_chromosome() for _ in range(POP_SIZE)]

# 4. Calculate Total Route Distance
def route_distance(chromosome):
    total = 0

    for i in range(GENE_LENGTH):
        city1 = chromosome[i]
        city2 = chromosome[(i + 1) % GENE_LENGTH]
        total += DISTANCE[city1][city2]

    return total

# 5. Fitness Function
# Shorter distance means higher fitness
def fitness_function(chromosome):
    return 1 / route_distance(chromosome)

# 6. Tournament Selection
def selection(population):
    i, j = random.sample(range(len(population)), 2)

    if fitness_function(population[i]) > fitness_function(population[j]):
        return population[i][:]

    return population[j][:]

# 7. Ordered Crossover
# Combine two parent routes without repeating locations
def crossover(parent1, parent2):
    if random.random() < CROSSOVER_RATE:

        start, end = sorted(random.sample(range(GENE_LENGTH), 2))

        child = [-1] * GENE_LENGTH
        child[start:end] = parent1[start:end]

        remaining = [x for x in parent2 if x not in child]

        j = 0
        for i in range(GENE_LENGTH):
            if child[i] == -1:
                child[i] = remaining[j]
                j += 1

        return child

    return parent1[:]

# 8. Mutation
# Swap two locations randomly
def mutate(chromosome):
    chromosome = chromosome[:]

    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(GENE_LENGTH), 2)
        chromosome[i], chromosome[j] = chromosome[j], chromosome[i]

    return chromosome

# 9. Main Genetic Algorithm
def genetic_algorithm():

    population = create_population()

    best_solution = min(population, key=route_distance)[:]
    best_cost = route_distance(best_solution)

    for generation in range(GENERATIONS):

        population.sort(key=route_distance)

        # Elitism: Preserve the best route
        next_population = [population[0][:]]

        # Selection, Crossover and Mutation
        while len(next_population) < POP_SIZE:

            parent1 = selection(population)
            parent2 = selection(population)

            child = crossover(parent1, parent2)
            next_population.append(mutate(child))

        population = next_population

        # Update the best route
        current_best = min(population, key=route_distance)
        current_cost = route_distance(current_best)

        if current_cost < best_cost:
            best_solution = current_best[:]
            best_cost = current_cost

        if (generation + 1) % 10 == 0:
            print(
                f"Generation {generation + 1}: "
                f"Best Distance = {best_cost}"
            )

    # 10. Display Results
    locations = [
        "Warehouse",
        "Location A",
        "Location B",
        "Location C",
        "Location D"
    ]

    print("\nOPTIMIZED DELIVERY ROUTE")

    for city in best_solution:
        print(locations[city], end=" -> ")

    print(locations[best_solution[0]])

    print("\nMinimum Route Distance:", best_cost)

    return best_solution

# 11. Execute
if __name__ == "__main__":
    random.seed(42)
    genetic_algorithm()

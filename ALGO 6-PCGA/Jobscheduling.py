
import random

# 1. Initialize Parameters
POP_SIZE = 16
GRID_SIZE = 4
NUM_JOBS = 6
NUM_MACHINES = 3
GENERATIONS = 50

CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.1

# Processing time of each job
PROCESSING_TIMES = [8, 6, 7, 5, 9, 4]

# 2. Calculate Job Scheduling Cost
# Cost is the maximum completion time (Makespan)
def makespan(chromosome):

    loads = [0] * NUM_MACHINES

    for i in range(NUM_JOBS):
        machine = chromosome[i]
        loads[machine] += PROCESSING_TIMES[i]

    return max(loads)

# 3. Create Initial Population
def create_population():

    return [
        [random.randrange(NUM_MACHINES)
         for _ in range(NUM_JOBS)]
        for _ in range(POP_SIZE)
    ]

# 4. Find Neighbouring Cells
# Each cell has four neighbours
def get_neighbors(population, index):

    row, col = divmod(index, GRID_SIZE)

    indices = [
        row * GRID_SIZE + (col - 1) % GRID_SIZE,
        row * GRID_SIZE + (col + 1) % GRID_SIZE,
        ((row - 1) % GRID_SIZE) * GRID_SIZE + col,
        ((row + 1) % GRID_SIZE) * GRID_SIZE + col
    ]

    return [population[i] for i in indices]

# 5. Calculate Fitness
# Lower makespan means better fitness
def fitness_function(chromosome):
    return makespan(chromosome)

# 6. Local Tournament Selection
def selection(neighbors):

    p1, p2 = random.sample(neighbors, 2)

    if fitness_function(p1) <= fitness_function(p2):
        return p1[:]

    return p2[:]

# 7. Single-Point Crossover
def crossover(parent1, parent2):

    if random.random() < CROSSOVER_RATE:

        point = random.randint(1, NUM_JOBS - 1)

        child = parent1[:point] + parent2[point:]

        return child

    return parent1[:]

# 8. Mutation
# Randomly assign a job to another machine
def mutate(chromosome):

    chromosome = chromosome[:]

    for i in range(NUM_JOBS):

        if random.random() < MUTATION_RATE:
            chromosome[i] = random.randrange(NUM_MACHINES)

    return chromosome

# 9. Main Parallel Cellular Genetic Algorithm
def pcga_algorithm():

    population = create_population()

    best_solution = min(population, key=makespan)[:]
    best_cost = makespan(best_solution)

    # 10. Repeat Optimization
    for generation in range(GENERATIONS):

        new_population = []

        # Update all cells using the old population
        for i in range(POP_SIZE):

            neighbors = get_neighbors(population, i)

            parent1 = selection(neighbors)
            parent2 = selection(neighbors)

            child = crossover(parent1, parent2)
            child = mutate(child)

            new_population.append(child)

        population = new_population

        # Elitism: Preserve the best solution
        if makespan(population[0]) > best_cost:
            population[0] = best_solution[:]

        current_best = min(population, key=makespan)
        current_cost = makespan(current_best)

        if current_cost < best_cost:
            best_solution = current_best[:]
            best_cost = current_cost

        # 11. Display Results
        print(
            f"Loop {generation + 1}: "
            f"Minimum Completion Time = {best_cost}"
        )

    # Display Final Schedule
    print("\nOPTIMIZED JOB SCHEDULING")

    for machine in range(NUM_MACHINES):

        jobs = [
            f"Job {i + 1}"
            for i in range(NUM_JOBS)
            if best_solution[i] == machine
        ]

        total = sum(
            PROCESSING_TIMES[i]
            for i in range(NUM_JOBS)
            if best_solution[i] == machine
        )

        print(
            f"Machine {machine + 1}: "
            f"{jobs}, Completion Time = {total}"
        )

    print("\nMinimum Makespan:", best_cost)

    return best_solution

# 12. Execute
if __name__ == "__main__":
    random.seed(42)
    pcga_algorithm()

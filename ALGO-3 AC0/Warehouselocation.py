
import random

# 1. Initialize Parameters
POP_SIZE = 20
NUM_SITES = 5
NUM_ZONES = 4
ITERATIONS = 50

ALPHA = 1.0
BETA = 2.0
EVAPORATION = 0.5
Q = 100

# Demand from four delivery zones
DEMAND = [20, 15, 25, 10]

# Distance from warehouse locations to delivery zones
DISTANCES = [
    [4, 8, 6, 9],
    [7, 3, 5, 6],
    [6, 7, 4, 5],
    [9, 6, 8, 3],
    [5, 5, 7, 7]
]

# 2. Calculate Transportation Cost
def transportation_cost(site):
    total = 0

    for i in range(NUM_ZONES):
        total += DEMAND[i] * DISTANCES[site][i]

    return total

# 3. Initialize Pheromones
def initialize_pheromones():
    return [1.0] * NUM_SITES

# 4. Calculate Heuristic Information
# Lower cost means higher desirability
def calculate_heuristic():
    return [
        1 / transportation_cost(i)
        for i in range(NUM_SITES)
    ]

# 5. Calculate Selection Probability
def calculate_probability(pheromone, heuristic):
    probabilities = []

    for i in range(NUM_SITES):
        value = (pheromone[i] ** ALPHA) * (heuristic[i] ** BETA)
        probabilities.append(value)

    total = sum(probabilities)

    return [p / total for p in probabilities]

# 6. Select Warehouse Location
def select_location(probabilities):
    return random.choices(
        range(NUM_SITES),
        weights=probabilities,
        k=1
    )[0]

# 7. Initialize Best Solution
def initialize_best():
    return None, float("inf")

# 8. Update Pheromones
def update_pheromones(pheromone, solutions):

    # Evaporation
    for i in range(NUM_SITES):
        pheromone[i] *= (1 - EVAPORATION)

    # Deposit new pheromones
    for site, cost in solutions:
        pheromone[site] += Q / cost

# 9. Main Ant Colony Optimization
def aco_algorithm():

    pheromone = initialize_pheromones()
    heuristic = calculate_heuristic()

    best_site, best_cost = initialize_best()

    # 10. Repeat Optimization
    for iteration in range(ITERATIONS):

        solutions = []

        for ant in range(POP_SIZE):

            probabilities = calculate_probability(
                pheromone, heuristic
            )

            site = select_location(probabilities)
            cost = transportation_cost(site)

            solutions.append((site, cost))

            if cost < best_cost:
                best_site = site
                best_cost = cost

        # Update pheromones
        update_pheromones(pheromone, solutions)

        # 11. Display Results
        print(
            f"Loop {iteration + 1}: "
            f"Minimum Transportation Cost = {best_cost}"
        )

    locations = [
        "Warehouse A",
        "Warehouse B",
        "Warehouse C",
        "Warehouse D",
        "Warehouse E"
    ]

    print("\nOPTIMIZED WAREHOUSE LOCATION")
    print("Best Location:", locations[best_site])
    print("Minimum Transportation Cost:", best_cost)

    return best_site

# 12. Execute
if __name__ == "__main__":
    random.seed(42)
    aco_algorithm()


import random

# 1. Initialize Parameters
POP_SIZE = 10
NUM_CLUSTERS = 3
DIMENSIONS = 2
ITERATIONS = 50

# Sample data points
DATA = [
    [1, 2], [2, 1], [2, 3], [3, 2],
    [7, 2], [8, 3], [9, 2], [8, 4],
    [4, 8], [5, 9], [6, 8], [5, 7]
]

MIN_X = 1
MAX_X = 9

# 2. Calculate Clustering Error
def clustering_error(wolf):

    centers = [
        wolf[i:i+2]
        for i in range(0, len(wolf), 2)
    ]

    total = 0

    for point in DATA:
        distance = min(
            (point[0] - c[0])**2 + (point[1] - c[1])**2
            for c in centers
        )
        total += distance

    return total

# 3. Create Initial Wolves
def create_wolves():
    return [
        [random.uniform(MIN_X, MAX_X)
         for _ in range(NUM_CLUSTERS * DIMENSIONS)]
        for _ in range(POP_SIZE)
    ]

# 4. Identify Alpha, Beta and Delta Wolves
def find_leaders(wolves):

    wolves.sort(key=clustering_error)

    alpha = wolves[0][:]
    beta = wolves[1][:]
    delta = wolves[2][:]

    return alpha, beta, delta

# 5. Calculate Fitness
# Lower clustering error means better solution
def fitness_function(wolf):
    return clustering_error(wolf)

# 6. Update Wolf Position
def update_position(wolf, alpha, beta, delta, a):

    new_position = []

    for d in range(len(wolf)):

        positions = []

        for leader in [alpha, beta, delta]:

            r1 = random.random()
            r2 = random.random()

            A = 2 * a * r1 - a
            C = 2 * r2

            D = abs(C * leader[d] - wolf[d])
            X = leader[d] - A * D

            positions.append(X)

        new_value = sum(positions) / 3

        new_position.append(
            max(MIN_X, min(MAX_X, new_value))
        )

    return new_position

# 7. Initialize Best Solution
def initialize_best(wolves):

    best = min(wolves, key=fitness_function)

    return best[:], fitness_function(best)

# 8. Update Wolf Population
def update_population(wolves, alpha, a):

    new_wolves = []

    for wolf in wolves:

        new_wolf = update_position(
            wolf, alpha, beta, delta, a
        )

        new_wolves.append(new_wolf)

    return new_wolves

# 9. Main Grey Wolf Optimization
def gwo_algorithm():

    wolves = create_wolves()

    best_solution, best_error = initialize_best(wolves)

    # 10. Repeat Optimization
    for iteration in range(ITERATIONS):

        alpha, beta, delta = find_leaders(wolves)

        if fitness_function(alpha) < best_error:
            best_solution = alpha[:]
            best_error = fitness_function(alpha)

        # Decrease parameter from 2 to 0
        a = 2 - 2 * iteration / ITERATIONS

        wolves = update_population(
            wolves, alpha, a
        )

        # Preserve best solution
        wolves[0] = best_solution[:]

        current_best = min(wolves, key=fitness_function)

        if fitness_function(current_best) < best_error:
            best_solution = current_best[:]
            best_error = fitness_function(current_best)

        # 11. Display Results
        print(
            f"Loop {iteration + 1}: "
            f"Minimum Clustering Error = {best_error:.4f}"
        )

    # Display Final Clusters
    centers = [
        best_solution[i:i+2]
        for i in range(0, len(best_solution), 2)
    ]

    print("\nOPTIMIZED DATA CLUSTERING")

    for i, center in enumerate(centers):
        print(
            f"Cluster {i + 1} Center: "
            f"({center[0]:.2f}, {center[1]:.2f})"
        )

    print("\nMinimum Clustering Error:", round(best_error, 4))

    return best_solution

# 12. Execute
if __name__ == "__main__":
    random.seed(42)
    gwo_algorithm()

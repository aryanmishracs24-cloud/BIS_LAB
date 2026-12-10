
import random

# 1. Initialize Parameters
POP_SIZE = 30
DIMENSIONS = 2
MIN_X = -10
MAX_X = 10
W = 0.7
C1 = 1.5
C2 = 1.5
ITERATIONS = 100

# 2. Define Matyas Function
# Objective is to find minimum value
def matyas_function(position):
    x, y = position
    return 0.26 * (x**2 + y**2) - 0.48 * x * y

# 3. Create Initial Particles
def create_particles():
    return [
        [random.uniform(MIN_X, MAX_X) for _ in range(DIMENSIONS)]
        for _ in range(POP_SIZE)
    ]

# 4. Initialize Velocities
def create_velocities():
    return [
        [random.uniform(-1, 1) for _ in range(DIMENSIONS)]
        for _ in range(POP_SIZE)
    ]

# 5. Calculate Fitness
# Lower function value means better solution
def fitness_function(position):
    return matyas_function(position)

# 6. Initialize Personal Best
def initialize_pbest(particles):
    return [p[:] for p in particles]

# 7. Find Global Best
def find_gbest(pbest):
    return min(pbest, key=fitness_function)[:]

# 8. Update Velocity and Position
def update_particle(particle, velocity, pbest, gbest):
    for d in range(DIMENSIONS):
        r1 = random.random()
        r2 = random.random()

        velocity[d] = (
            W * velocity[d]
            + C1 * r1 * (pbest[d] - particle[d])
            + C2 * r2 * (gbest[d] - particle[d])
        )

        particle[d] += velocity[d]
        particle[d] = max(MIN_X, min(MAX_X, particle[d]))

# 9. Main Particle Swarm Optimization
def pso_algorithm():

    particles = create_particles()
    velocities = create_velocities()

    pbest = initialize_pbest(particles)
    pbest_values = [fitness_function(p) for p in pbest]

    gbest = find_gbest(pbest)
    gbest_value = fitness_function(gbest)

    # 10. Repeat Optimization
    for iteration in range(ITERATIONS):

        for i in range(POP_SIZE):

            update_particle(
                particles[i], velocities[i], pbest[i], gbest
            )

            current_value = fitness_function(particles[i])

            if current_value < pbest_values[i]:
                pbest[i] = particles[i][:]
                pbest_values[i] = current_value

            if current_value < gbest_value:
                gbest = particles[i][:]
                gbest_value = current_value

        # 11. Display Results
        print(
            f"Loop {iteration + 1}: "
            f"Minimum Function Value = {gbest_value:.10f}"
        )

    print("\nOPTIMIZED MATYAS FUNCTION")
    print("Best X =", round(gbest[0], 6))
    print("Best Y =", round(gbest[1], 6))
    print("Minimum Function Value =", gbest_value)

    return gbest

# 12. Execute
if __name__ == "__main__":
    random.seed(42)
    pso_algorithm()

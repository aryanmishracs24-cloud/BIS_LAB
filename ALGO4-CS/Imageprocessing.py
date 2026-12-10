
import cv2
import numpy as np
import random
import math

# 1. Initialize Parameters
POP_SIZE = 15
ITERATIONS = 50
PA = 0.25
ALPHA = 1.0
BETA = 1.5

# 2. Load Grayscale Image
image = cv2.imread("input.jpg", 0)

if image is None:
    raise ValueError("Image not found. Keep input.jpg in the program folder.")

# 3. Calculate Image Segmentation Error
def segmentation_error(threshold):
    threshold = int(threshold)

    background = image[image <= threshold]
    foreground = image[image > threshold]

    if len(background) == 0 or len(foreground) == 0:
        return float("inf")

    error = (
        len(background) * np.var(background)
        + len(foreground) * np.var(foreground)
    ) / image.size

    return error

# 4. Create Initial Nests
def create_nests():
    return [random.randint(0, 255) for _ in range(POP_SIZE)]

# 5. Calculate Fitness
# Lower segmentation error means better solution
def fitness_function(threshold):
    return segmentation_error(threshold)

# 6. Generate New Cuckoo Using Levy Flight
def levy_flight():
    u = random.gauss(0, 1)
    v = random.gauss(0, 1)

    return u / (abs(v) ** (1 / BETA) + 0.000001)

# 7. Update Cuckoo Position
def update_nest(nest, best):
    step = ALPHA * levy_flight()
    new_nest = nest + step * (nest - best)

    return max(0, min(255, int(new_nest)))

# 8. Abandon Worst Nests
def abandon_nests(nests):
    count = int(PA * POP_SIZE)

    nests.sort(key=fitness_function)

    for i in range(POP_SIZE - count, POP_SIZE):
        nests[i] = random.randint(0, 255)

    return nests

# 9. Main Cuckoo Search Algorithm
def cuckoo_search():

    nests = create_nests()

    best_nest = min(nests, key=fitness_function)
    best_error = fitness_function(best_nest)

    # 10. Repeat Optimization
    for iteration in range(ITERATIONS):

        for i in range(POP_SIZE):

            new_nest = update_nest(nests[i], best_nest)

            if fitness_function(new_nest) < fitness_function(nests[i]):
                nests[i] = new_nest

            if fitness_function(nests[i]) < best_error:
                best_nest = nests[i]
                best_error = fitness_function(best_nest)

        nests = abandon_nests(nests)

        current_best = min(nests, key=fitness_function)

        if fitness_function(current_best) < best_error:
            best_nest = current_best
            best_error = fitness_function(best_nest)

        # 11. Display Results
        print(
            f"Loop {iteration + 1}: "
            f"Best Threshold = {best_nest}, "
            f"Minimum Error = {best_error:.4f}"
        )

    # Apply optimized threshold
    _, segmented_image = cv2.threshold(
        image, best_nest, 255, cv2.THRESH_BINARY
    )

    cv2.imwrite("segmented_image.png", segmented_image)

    print("\nOPTIMIZED IMAGE PROCESSING")
    print("Best Threshold:", best_nest)
    print("Minimum Segmentation Error:", round(best_error, 4))
    print("Segmented Image Saved Successfully")

    return best_nest

# 12. Execute
if __name__ == "__main__":
    random.seed(42)
    cuckoo_search()

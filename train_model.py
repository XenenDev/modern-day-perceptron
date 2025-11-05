#TRAIN MODEL CODE
import os
import json

from PIL import Image

SIZE = (20, 20)  # width, height
TRAINING_IMAGE_DIR_PATH = "training_images\\"


def vector_dot_product(vec1: list[list[int]], vec2: list[list[int]]) -> float:
    r = list()
    for yi, y in enumerate(vec1):
        for xi, x in enumerate(y):
            # pixel * activation value
            r.append(x * vec2[yi][xi])
    return sum(r)


def vector_mult(vec1: list[list[int]], vec2: list[list[int]]) -> list[list[int]]:
    r = [[100 for i in range(20)] for j in range(20)]
    for yi, y in enumerate(vec1):
        for xi, x in enumerate(y):
            r[yi][xi] = x * vec2[yi][xi]  # pixel * activation value
    return r


def add_to_weights(weights: list[list[int]], image_matrix: tuple[tuple[int]]):
    for yi, y in enumerate(image_matrix):
        for xi, x in enumerate(y):
            weights[yi][xi] += x
    return weights


def subtract_from_weights(weights: list[list[int]], image_matrix: tuple[tuple[int]]):
    for yi, y in enumerate(image_matrix):
        for xi, x in enumerate(y):
            weights[yi][xi] -= x
    return weights


# LOAD IMAGES
filepaths = os.listdir(TRAINING_IMAGE_DIR_PATH)
images = []

if len(filepaths) == 0:
    print(f"No Images found in training images folder '{TRAINING_IMAGE_DIR_PATH}'")
    exit()

for p in filepaths:
    pixels = Image.open(TRAINING_IMAGE_DIR_PATH + p).load()
    loaded_image = tuple([tuple([int(pixels[x, y] / 255) for x in range(SIZE[0])]) for y in range(SIZE[1])])  # 2d array of pixels
    images.append([loaded_image, p.startswith("circle")])

# MODEL SETUP
weights = [[0 for x in range(SIZE[0])] for y in range(SIZE[1])]
bias = 20

print(f"All {len(images)} images loaded. Starting training ...")

# LEARNING
correct = 0
count = 0
while correct < len(images):
    correct = 0
    for image in images:
        image_matrix = image[0]
        is_circle = image[1]
        is_circle_guess = vector_dot_product(image_matrix, weights) > bias

        if is_circle_guess == is_circle:
            correct += 1
        elif (not is_circle) and is_circle_guess:
            weights = subtract_from_weights(weights, image_matrix)
        elif is_circle and (not is_circle_guess):
            weights = add_to_weights(weights, image_matrix)
        
    count += 1

    if count % 10 == 0:
        print(f"Score: {correct}/{len(images)},  {round((correct / len(images)) * 100, 1)} % " +
                "-" * (int((correct / len(images)) * 100)-80) + str(int((correct / len(images)) * 100))
        )

print(f"Score: {correct}/{len(images)},  {round((correct / len(images)) * 100, 1)} % " +
                "-" * (int((correct / len(images)) * 100)-80) + str(int((correct / len(images)) * 100))
    )

with open("weights.json", "w") as f:
    f.write(json.dumps({"weights": weights, "bias": bias}))

print(f"Model (Bias: {bias}) Trained in {count} iteration(s) with {len(images)} photos and Saved as 'weights.json' in '{os.getcwd()}'")
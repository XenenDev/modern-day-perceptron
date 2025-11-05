import os
import json

from PIL import Image

SIZE = (20, 20)  # width, height
TESTING_IMAGE_DIR_PATH = "testing_images\\"


def vector_dot_product(vec1: list[list[int]], vec2: list[list[int]]) -> float:  # vec 2 is weights
    r = list()
    for yi, y in enumerate(vec1):
        for xi, x in enumerate(y):
            r.append(x * vec2[yi][xi])  # pixel * activation value
    return sum(r)

filepaths = os.listdir(TESTING_IMAGE_DIR_PATH)
images = []

if len(filepaths) == 0:
    print(f"No Images found in testing images folder '{TESTING_IMAGE_DIR_PATH}'")
    exit()

for p in filepaths:
    pixels = Image.open(TESTING_IMAGE_DIR_PATH + p).load()
    loaded_image = tuple([tuple([int(pixels[x, y] / 255) for x in range(SIZE[0])]) for y in range(SIZE[1])])  # 2d array of pixels
    images.append([loaded_image, p.startswith("circle"), p])

with open("weights.json", "r") as f:
    loaded_weights = json.loads(f.read())

weights = loaded_weights["weights"]
bias = loaded_weights["bias"]

print(f"All {len(images)} images and weights loaded. Starting training ...")

correct = 0
for image in images:
    image_matrix = image[0]
    is_circle = image[1]

    activation = vector_dot_product(image_matrix, weights)

    if activation > bias:
        print(f"{'☑' if is_circle else '☒'}   GUESS: Circle,   SHAPE: {'Circle' if is_circle else 'Square'},   SCORE: {activation},   FILE: {image[2]}")
        if is_circle:
            correct += 1
    else:
        print(f"{'☒' if is_circle else '☑'}   GUESS: Square,   SHAPE: {'Circle' if is_circle else 'Square'},   SCORE: {activation},   FILE: {image[2]}")
        if not is_circle:
            correct += 1

print(f"BIAS: {bias}")
print(f"Correct: {correct}/{len(images)}    Score: {round((correct / len(images)) * 100, 1)} %")

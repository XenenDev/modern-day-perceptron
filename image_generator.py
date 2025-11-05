#Generate an assortment of random square and circle Images
from PIL import Image
from random import randint
from math import sqrt

SIZE = (20, 20)  # width, height
WRITE_IMAGE_DIR_PATH = "training_images\\" if int(input("Populate Training(1) or Testing(2) Folder: ")[0]) <= 1 else "testing_images\\"

images = []
quantity = int(input("Enter how many images to make: "))
for x in range(quantity):
    images.append(Image.new("L", (SIZE[0], SIZE[1])))

gen_circle = input("Make Circles (Y) or Make Squares (N): ").strip().upper()[0] == "Y"

if gen_circle:
    for image in images:
        im = image.load()

        origin = (randint(2, SIZE[0]-3), randint(2, SIZE[1]-3))
        size = max(3, min(min(origin[0], SIZE[0] - origin[0]), min(origin[1], SIZE[1] - origin[1])))
        if size > 5: size = 5

        for x in range(SIZE[0]):
            for y in range(SIZE[1]):
                if round(sqrt((origin[0] - x)**2 + (origin[1] - y)**2)) < size:
                    im[x,y] = 255

    for i, image in enumerate(images, start=0):
        image.save(f"{WRITE_IMAGE_DIR_PATH}circle ({i}).png")
else:
    for image in images:
        im = image.load()

        x1, y1 = randint(3, SIZE[0] - 1), randint(3, SIZE[1] - 1)
        x2, y2 = randint(x1, SIZE[0]), randint(y1, SIZE[1])

        for x in range(SIZE[0]):
            for y in range(SIZE[1]):
                if x1 <= x <= x2 and y1 <= y <= y2:
                    im[x,y] = 255

    for i, image in enumerate(images, start=0):
        image.save(f"{WRITE_IMAGE_DIR_PATH}square ({i}).png")

print(f"{quantity} {['Squares', 'Circles'][int(gen_circle)]} Generated in Folder: {WRITE_IMAGE_DIR_PATH}")
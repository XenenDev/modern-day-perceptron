from PIL import Image
import json

SIZE = (20, 20)  # width, height

with open("weights.json", "r") as f:
    weights = json.loads(f.read()).get("weights")

image = Image.new("L", SIZE)
image_data = image.load()

most, least = max(weights[0]), max(weights[0])
for layer in weights:
    most = max(layer) if max(layer) > most else most
    least = min(layer) if min(layer) < least else least

for x in range(SIZE[0]):
    for y in range(SIZE[1]):
        image_data[x, y] = int((weights[y][x] + abs(least)) / (most + abs(least)) * 255)

image.save("weights_vis.png")

print(f"Done.")
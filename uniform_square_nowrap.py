import numpy as np
import sdot
from PIL import Image

num_points = 1024
img_size = 256
seed = 0

def print_cost(iteration, positions, plan):
    print(f"iteration {iteration}: W2^2 = {float(plan.cost):.9g}")

p = sdot.quantization(
    sdot.Box([0, 0], [1, 1]),  # uniform unit square
    num_points,                # number of points
    periodicity=False,         # Don't wrap
    seed=seed,
    callback=print_cost
)
p = np.asarray(p) % 1.0        # points can drift outside [0,1)

np.savetxt(f"uniform_square_nowrap_{num_points}.txt", p, delimiter=", ", newline=",\n", fmt="%.9g")
np.savetxt(f"uniform_square_nowrap_{num_points}.h", p, delimiter="f, ", newline="f,\n", fmt="%.9g")

# Save the points as a PNG image for visualization
img = np.full((img_size, img_size), 255, dtype=np.uint8)
px = np.clip((p[:, 0] * img_size).astype(int), 0, img_size - 1)
py = np.clip(((1.0 - p[:, 1]) * img_size).astype(int), 0, img_size - 1)  # Flips Y so 0 is bottom
img[py, px] = 0
Image.fromarray(img).save(f"uniform_square_nowrap_{num_points}.png")

# Save a 2x2 tiled version of the image that is toroidally shifted so that the original image is centered
tiled_img = np.tile(img, (2, 2))
tiled_img = np.roll(tiled_img, (img_size // 2, img_size // 2), axis=(0, 1))
Image.fromarray(tiled_img).save(f"uniform_square_nowrap_{num_points}_tiled.png")

# draw an outline around the original image in the tiled image
tiled_img[int(img_size*1/2), :] = 224
tiled_img[int(img_size*3/2), :] = 224
tiled_img[:, int(img_size*1/2)] = 224
tiled_img[:, int(img_size*3/2)] = 224
Image.fromarray(tiled_img).save(f"uniform_square_nowrap_{num_points}_tiled_border.png")

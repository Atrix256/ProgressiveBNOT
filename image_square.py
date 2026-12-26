import sys
import numpy as np
import sdot
from PIL import Image
from pathlib import Path

num_points = 1024 #*64
img_size = 512
seed = 0
density_file = "zebras.png"
dark_is_dense = True  # False: bright areas get more points. True: stippling style
density_floor = 1e-5   # minimum density

def print_cost(iteration, positions, plan):
    print(f"iteration {iteration}: W2^2 = {float(plan.cost):.9g}")

# Load as grayscale in [0, 1]. Values are used as-is (no sRGB to linear conversion)
density = np.asarray(Image.open(density_file).convert("L"), dtype=np.float64) / 255.0
if dark_is_dense:
    density = 1.0 - density

# Large pure black regions can stop the transport solver from converging
density = np.maximum(density, density_floor)

# Images are [row, column] with row 0 at the top. sdot wants [x, y] with y going up
density = density[::-1, :].T.copy()

# sdot fits the longest side to length 1 and keeps the aspect ratio
extent = np.array(density.shape) / max(density.shape)

p = sdot.quantization(
    sdot.Image(density),
    num_points,                # number of points
    periodicity=False,         # Don't wrap
    seed=seed,
    callback=print_cost
)
# Back to [0,1)^2. A non-square image is stretched to fill the square: remove
# "/ extent" to keep its aspect ratio instead
p = np.clip(np.asarray(p) / extent, 0.0, np.nextafter(1.0, 0.0))

np.savetxt(f"image_square_{Path(density_file).stem}_{num_points}.txt", p, delimiter=", ", newline=",\n", fmt="%.9g")
np.savetxt(f"image_square_{Path(density_file).stem}_{num_points}.h", p, delimiter="f, ", newline="f,\n", fmt="%.9g")

# Save the points as a PNG image for visualization
img = np.full((img_size, img_size), 255, dtype=np.uint8)
px = np.clip((p[:, 0] * img_size).astype(int), 0, img_size - 1)
py = np.clip(((1.0 - p[:, 1]) * img_size).astype(int), 0, img_size - 1)  # Flips Y so 0 is bottom
img[py, px] = 0
Image.fromarray(img).save(f"image_square_{Path(density_file).stem}_{num_points}.png")
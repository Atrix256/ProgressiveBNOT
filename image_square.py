import sys
import numpy as np
import sdot
from PIL import Image
from pathlib import Path

num_points = 4096 # 4096, 16384, 65536
img_size = 512
seed = 0
density_file = "zebras.png" # zebras.png, tree.png, flower.png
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

# Save the points as a PNG image, splatting a small gaussian at each one
sigma = 0.7                        # blob size, in pixels
radius = int(np.ceil(3 * sigma))   # how far out to evaluate each blob

img = np.ones((img_size, img_size))  # 1 = white, 0 = black

for u, v in p:
    # Fractional position in pixel units. Flips Y so 0 is bottom
    cx = u * img_size
    cy = (1.0 - v) * img_size

    # Pixels touched by this blob, clipped to the image
    x0, x1 = max(int(cx) - radius, 0), min(int(cx) + radius + 1, img_size)
    y0, y1 = max(int(cy) - radius, 0), min(int(cy) + radius + 1, img_size)

    # Offsets from the point to the pixel centers (hence the + 0.5)
    dx = np.arange(x0, x1) + 0.5 - cx
    dy = np.arange(y0, y1) + 0.5 - cy

    # The 2D gaussian is separable, peak value 1
    blob = np.outer(np.exp(-dy**2 / (2 * sigma**2)),
                    np.exp(-dx**2 / (2 * sigma**2)))

    # Composite black over what's there, so overlaps never go below 0
    img[y0:y1, x0:x1] *= 1.0 - blob

Image.fromarray(np.round(img * 255).astype(np.uint8)).save(
    f"image_square_{Path(density_file).stem}_{num_points}.png")

import sys
import numpy as np
import sdot
from PIL import Image
import os
import time

start_time = time.perf_counter()

os.makedirs("out", exist_ok=True)

if len(sys.argv) < 3:
    print("Usage: python uniform_disk.py <num_points> <img_size> [seed]")
    sys.exit(1)

num_points = int(sys.argv[1])
img_size = int(sys.argv[2])
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0

def print_cost(iteration, positions, plan):
    print(f"iteration {iteration}: W2^2 = {float(plan.cost):.9g}")

# unit disk as a 256-sided polygon
t = np.linspace(0, 2*np.pi, 256, endpoint=False)
disk = sdot.ConvexHull(np.c_[np.cos(t), np.sin(t)])

p = sdot.quantization(
    disk,                      # unit disk
    num_points,                # number of points
    seed=seed,
    callback=print_cost
)
p = np.asarray(p) * 0.5 + 0.5
p = np.asarray(p) % 1.0        # points can drift outside [0,1)

print(f"\n{time.perf_counter() - start_time:.4f}s\nWriting out/uniform_disk_{num_points}\n")

np.savetxt(f"out/uniform_disk_{num_points}.txt", p, delimiter=", ", newline=",\n", fmt="%.9g")

def make_background(img_size, grey=0.85):
    # pixel center offsets from the image center, in pixels
    c = np.arange(img_size) + 0.5 - img_size / 2
    dist = np.hypot(c[None, :], c[:, None])

    # radius 0.5 in [0,1] space is img_size/2 pixels
    # coverage ramps over 1 pixel at the edge, for antialiasing
    coverage = np.clip(img_size / 2 - dist + 0.5, 0.0, 1.0)

    # blend from white (1) to grey
    return 1.0 - coverage * (1.0 - grey)

# Save the points as a PNG image, splatting a small gaussian at each one
sigma = 0.7                        # blob size, in pixels
radius = int(np.ceil(3 * sigma))   # how far out to evaluate each blob

img = make_background(img_size)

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
    f"out/uniform_disk_{num_points}.png")

# Optional: remap to make density linear in radius
if True:
    # get vectors from center to each point
    v = p - 0.5

    # get the current radius, and the desired radius
    r = np.hypot(v[:, 0], v[:, 1])
    desired_r = np.square(r * 2.0) / 2.0

    # make the new points
    p = 0.5 + v * (desired_r / r)[:, np.newaxis]

    # Save the points as a PNG image, splatting a small gaussian at each one
    sigma = 0.7                        # blob size, in pixels
    radius = int(np.ceil(3 * sigma))   # how far out to evaluate each blob

    img = make_background(img_size)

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
        f"out/uniform_disk_remapped_{num_points}.png")

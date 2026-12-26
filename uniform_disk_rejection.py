import sys
import numpy as np
import sdot
from PIL import Image
import os
import time
import math

start_time = time.perf_counter()

os.makedirs("out", exist_ok=True)

if len(sys.argv) < 3:
    print("Usage: python uniform_disk_rejection.py <num_points> <img_size> [seed]")
    sys.exit(1)

num_points = int(sys.argv[1])
img_size = int(sys.argv[2])
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0

# compensate num_points
# 1) We are generating points in a square, not a circle, so some will be rejected
# 2) We want to make sure we have enough points after rejection, so make extra
num_points_square = int(num_points / (math.pi * 0.5 * 0.5) * 1.5)

print(f"Generating {num_points_square} points in a square to get {num_points} points in a disk\n")

def print_cost(iteration, positions, plan):
    print(f"iteration {iteration}: W2^2 = {float(plan.cost):.9g}")

p = sdot.quantization(
    sdot.Box([0, 0], [1, 1]),  # uniform unit square
    num_points_square,                # number of points
    periodicity=False,         # Don't wrap
    seed=seed,
    callback=print_cost
)
p = np.asarray(p) % 1.0        # points can drift outside [0,1)

# find the num_points number of points closest to the center (0.5, 0.5)
dist_sq = np.sum((p - 0.5) ** 2, axis=1)
closest_indices = np.argpartition(dist_sq, num_points - 1)[:num_points]

# rescale about the center so the farthest selected point is at radius 0.5
radius = np.sqrt(dist_sq[closest_indices[-1]])
p = 0.5 + (p[closest_indices] - 0.5) * (0.5 / radius)

print(f"\n{time.perf_counter() - start_time:.4f}s\nWriting out/uniform_disk_rejection_{num_points}\n")

np.savetxt(f"out/uniform_disk_rejection_{num_points}.txt", p, delimiter=", ", newline=",\n", fmt="%.9g")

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
    f"out/uniform_disk_rejection_{num_points}.png")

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
        f"out/uniform_disk_rejection_remapped_{num_points}.png")


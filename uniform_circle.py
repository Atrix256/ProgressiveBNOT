import numpy as np
import sdot
from PIL import Image

num_points = 1024
img_size = 256
seed = 0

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

np.savetxt(f"uniform_circle_{num_points}.txt", p, delimiter=", ", newline=",\n", fmt="%.9g")
np.savetxt(f"uniform_circle_{num_points}.h", p, delimiter="f, ", newline="f,\n", fmt="%.9g")

# Save the points as a PNG image for visualization
img = np.full((img_size, img_size), 255, dtype=np.uint8)
px = np.clip((p[:, 0] * img_size).astype(int), 0, img_size - 1)
py = np.clip(((1.0 - p[:, 1]) * img_size).astype(int), 0, img_size - 1)  # Flips Y so 0 is bottom
img[py, px] = 0
Image.fromarray(img).save(f"uniform_circle_{num_points}.png")

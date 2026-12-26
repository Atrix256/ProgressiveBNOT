# ProgressiveBNOT
Making progressive blue noise with semi discrete optimal transport.

|   | Points | Tiled | Tiled Border |
| :--- | :--- | :--- | :--- |
| Uniform Square | ![](uniform_square_nowrap_1024.png) | ![](uniform_square_nowrap_1024_tiled.png) | ![](uniform_square_nowrap_1024_tiled_border.png) |
| Uniform Square Toroidal | ![](uniform_square_1024.png) | ![](uniform_square_1024_tiled.png) | ![](uniform_square_1024_tiled_border.png) |

|   |   |
| :--- | :--- |
| Uniform Disk | ![](uniform_circle_1024.png) |

|   | Source | 64K Points | 16K Points | 4K Points |
| :--- | :--- | :--- | :--- | :--- |
| Flower | ![](flower.png) | ![](image_square_flower_65536.png) | ![](image_square_flower_16384.png) | ![](image_square_flower_4096.png) |
| Tree | ![](tree.png) | ![](image_square_tree_65536.png) | ![](image_square_tree_16384.png) | ![](image_square_tree_4096.png) |
| Zebras | ![](zebras.png) | ![](image_square_zebras_65536.png) | ![](image_square_zebras_16384.png) | ![](image_square_zebras_4096.png) |


TODO:
* have a version that makes tiles from multiple images, and makes them seamless at the borders (could do wang tiles this way)
* then make a version that orders the points for progressiveness
* put results here in the md file
* make an image showing the proper density of the SAO spiral point set
 * still want to solve that if we can.
 * maybe by warping a uniform point set (what warp?)

Blog notes:
* stealthy blue noise (link) is soa, but this is real easy and also high quality.
 * also link gaussian blue noise (link), which is also on the pareto frontier for state of the art
* chekc out BNOT paper for more info including a way to keep from crystals forming (link to bnot)
 * bnot: https://geometry.caltech.edu/BlueNoise/bluenoise.html
* this is useful for making representative points sets of a distribution, to init FAST. link IS FAST.
* for a generic function, make it into a grid (image)
* how does semi discrete ot compare to lloyd relaxation? it has 2 optimizations in a loop.
* can change seed to make different point sets
* for stippling, looked WAY better after i splatted little gaussian blobs at fractional pixel locations, instead of making a black pixel at the integer rounded pixel locations (show the .old vs the result)

# ProgressiveBNOT
Making various kinds of blue noise with semi discrete optimal transport.

made with [uniform_square_nowrap.py](uniform_square_nowrap.py) and [uniform_square.py](uniform_square.py)

|   | Points | Tiled | Tiled With Border |
| :--- | :--- | :--- | :--- |
| Uniform Square | ![](out/uniform_square_nowrap_1024.png) | ![](out/uniform_square_nowrap_1024_tiled.png) | ![](out/uniform_square_nowrap_1024_tiled_border.png) |
| Uniform Square Toroidal | ![](out/uniform_square_1024.png) | ![](out/uniform_square_1024_tiled.png) | ![](out/uniform_square_1024_tiled_border.png) |

Made with [uniform_disk.py](uniform_disk.py) and [uniform_disk_rejection.py](uniform_disk_rejection.py)
|   | Points | Remapped Linear Radius |
| :--- | :--- | :--- |
| Uniform Disk (1024) | ![](out/uniform_disk_1024.png) | ![](out/uniform_disk_remapped_1024.png) |
| Uniform Disk Rejection (1024) | ![](out/uniform_disk_rejection_1024.png) | ![](out/uniform_disk_rejection_remapped_1024.png) |
| Uniform Disk (11) | ![](out/uniform_disk_11.png) | ![](out/uniform_disk_remapped_11.png) |
| Uniform Disk Rejection (11) | ![](out/uniform_disk_rejection_11.png) | ![](out/uniform_disk_rejection_remapped_11.png) |

Made with [image.py](image.py)
|   | Source | 64K Points | 16K Points | 4K Points |
| :--- | :--- | :--- | :--- | :--- |
| Flower | ![](flower.png) | ![](out/image_flower_65536.png) | ![](out/image_flower_16384.png) | ![](out/image_flower_4096.png) |
| Tree | ![](tree.png) | ![](out/image_tree_65536.png) | ![](out/image_tree_16384.png) | ![](out/image_tree_4096.png) |
| Zebras | ![](zebras.png) | ![](out/image_zebras_65536.png) | ![](out/image_zebras_16384.png) | ![](out/image_zebras_4096.png) |


TODO:
* make an image of disk with linear radius and try making points from that
* have a version that makes tiles from multiple images, and makes them seamless at the borders (could do wang tiles this way)
* then make a version that orders the points for progressiveness
* put results here in the md file
* make an image showing the proper density of the SAO spiral point set
 * still want to solve that if we can.
 * warping looks real bad (uniform_disk.py has it)
 * maybe try making a circle image that has the right density?
 * could also pick a point at random within a "blue noise point in square" set and get the N closest points for desired N. That will give you N blue noise points in a circle, without favoring the edge of the circle or similar. Then can try warping that. This is rejection sampling. watch out for edge of square, unless doing toroidal logic and using toroidal bn
* also want to try toroidal progressive point set for taa

Blog notes:
* go in readme.md order for showing how to do it and results
* stealthy blue noise (link) is soa, but this is real easy and also high quality. (https://dl.acm.org/doi/10.1145/3842562)
 * also link gaussian blue noise (link), which is also on the pareto frontier for state of the art (https://doi.org/10.2312/cgvc.20241226)
* chekc out BNOT paper for more info including a way to keep from crystals forming (link to bnot)
 * bnot: https://geometry.caltech.edu/BlueNoise/bluenoise.html
* this is useful for making representative points sets of a distribution
 * like to init FAST. link IS FAST.
 * for a generic function, make it into a grid (image)
* how does semi discrete ot compare to lloyd relaxation? it has 2 optimizations in a loop.
* can change seed to make different point sets
* for stippling, looked WAY better after i splatted little gaussian blobs at fractional pixel locations, instead of making a black pixel at the integer rounded pixel locations (show the .old vs the result)
 * and mention connection to gaussian splats
* uniform disk was made with geometry. you could do other shapes!
* uniform disk vs uniform disk rejection - the border is sharper with disk. stays away from edges instead of a cookie cutter out. No bias to keep away from the edge.

How to generate blue noise wang tiles
* To get a clean edge color, you make a temp image which has both sides of that edge, do a BN solve.
 * that gives you the negative and positive side points to use as constraints for generating other tiles using that noise color.
 ? are the corners a problem? probably

! could make an infinite scroll / infinite zoom demo in gigi of these blue noise wang tiles
python ./uniform_square_nowrap.py 1024 256 0
python ./uniform_square.py 1024 256 0
python ./uniform_disk.py 11 256 0
python ./uniform_disk_rejection.py 11 256 0
python ./uniform_disk.py 1024 256 0
python ./uniform_disk_rejection.py 1024 256 0

python ./image.py zebras.png 4096 512 512 0
python ./image.py zebras.png 16384 512 512 0
python ./image.py zebras.png 65536 512 512 0

python ./image.py flower.png 4096 512 512 0
python ./image.py flower.png 16384 512 512 0
python ./image.py flower.png 65536 512 512 0

python ./image.py tree.png 4096 512 512 0
python ./image.py tree.png 16384 512 512 0
python ./image.py tree.png 65536 512 512 0

python ./image.py blobnoise_2x1.png 16384 1024 512 0

cd /home/claude/art/envA
python3 scene3.py 6144 1536 a,b moon; for v in a b; do python3 post3.py moon_$v 4096; rm moon_$v.exr; done; echo ALLDONE

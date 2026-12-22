cd /home/claude/art/envA
for p in "japan a,c" "swiss a,b" "himal a,b"; do set -- $p; python3 scene3.py 6144 1536 $2 $1; for v in ${2//,/ }; do python3 post3.py $1_$v 4096; rm $1_$v.exr; done; done; echo ALLDONE

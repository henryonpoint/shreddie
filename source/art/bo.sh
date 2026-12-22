cd /home/claude/art; for n in "$@"; do python3 src/build.py $n > log_$n.txt 2>&1; grep -E "verts|Error|line " log_$n.txt | tail -4; done

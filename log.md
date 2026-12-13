# Verification record

The six- and eight-party search started with a nested tripartite expression. Its star ranks modulo 101 were 62 and 254. Reordering the terms exposed a cyclic inequality with one extra input. The final verification uses neither search data nor modular rank assumptions.

The seam rule was checked on the full cubes. For the rank check, the first saturating heavy leaf is selected in increasing bit order. The tree starts at the least exceptional mask and tests added bits in increasing order. Each tree star was evaluated by its two possible hub placements. The independent dense checks at six and eight parties used all nonempty entropy coordinates excluding the purifier, except for the deleted BE coordinate.

The following commands returned identical standard output with successful exit status:

```sh
python3 -B verify.py
python3 -BO verify.py
python3 -BOO verify.py
```

```text
N=6 edges=192 exceptional=10 rank=62 abs_det=2^63
N=8 edges=1024 exceptional=26 rank=254 abs_det=2^320
N=10 edges=5120 exceptional=52 rank=1022 abs_det=2^1427
N=12 edges=24576 exceptional=90 rank=4094 abs_det=2^5974
N=14 edges=114688 exceptional=142 rank=16382 abs_det=2^24327
```

SHA-256 of the five output lines with LF endings, including the final LF: `47b62c5419d135eac044142ca0443d19d1c7b122def5b03f3bd0e5f52a8efc08`. The separate `SHA256SUMS` manifest covers the three documents and verifier, excluding itself.

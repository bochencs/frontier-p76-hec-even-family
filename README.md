# Even-party holographic entropy facets

For every even $N\ge6$, a single change at the seam of a cyclic contraction gives a genuine static holographic entropy cone facet with $N$ positive and $N+1$ negative unit terms. `Proof.md` gives the inequality, the map, a deterministic basis of saturating stars and the determinant of an ordinary entropy minor. The argument for arbitrary $N$ does not extrapolate from finite checks.

## Reproduce

Run from this directory with Python 3.10 or later. Only the standard library is used.

```sh
python3 -B verify.py
shasum -a 256 -c SHA256SUMS
```

| Parties | Cube inputs | Checked edges | Saturating stars and rank | Absolute determinant, omit BE |
|---:|---:|---:|---:|---:|
| 6 | 64 | 192 | 62 | $2^{63}$ |
| 8 | 256 | 1024 | 254 | $2^{320}$ |
| 10 | 1024 | 5120 | 1022 | $2^{1427}$ |
| 12 | 4096 | 24576 | 4094 | $2^{5974}$ |
| 14 | 16384 | 114688 | 16382 | $2^{24327}$ |

`verify.py` constructs all cuts and all map values, checks every terminal and cube edge, and evaluates both sides on every selected graph. An edge check suffices for all pairs by shortest paths. The verifier computes the exceptional quartets from exact min-cuts and compares them to the independently specified list. It checks the triangular pivots in even character coordinates, reusing the top character sum for stars identical up to relabeling. It converts the resulting product to the ordinary minor and also runs dense fraction-free elimination at six and eight parties. No saved witness tables, numerical tolerances or random choices are used.

Terminals are bits in order $L_0,\ldots,L_{r-1},F,M_0,\ldots,M_{r-1},B,E$ with $r=N/2-1$. Bit zero is least significant. `inequality(r)` returns positive and negative cut masks in map order. Each entry of `stars` is `(support, heavy, excess)`: one hub joins every supported terminal with unit weight, increased by `excess` on the leaf indicated by the one-bit mask `heavy`. Other terminals are isolated. The order of generation can be permuted to the triangular order in the proof.

## Literature

The graph model and contraction method come from Bao et al. The use of weighted stars to replace missing basis vectors follows the approach of Czech, Liu and Yu. Here the coordinates are even sign characters and the replacement rule is a tree on quartets.

- N. Bao, S. Nezami, H. Ooguri, B. Stoica, J. Sully and M. Walter, *The Holographic Entropy Cone*, JHEP 09 (2015) 130. DOI `10.1007/JHEP09(2015)130`, arXiv:1505.07839.
- B. Czech and Y. Wang, *A holographic inequality for N=7 regions*, JHEP 01 (2023) 101. DOI `10.1007/JHEP01(2023)101`, arXiv:2209.10547.
- B. Czech, S. Shuai, Y. Wang and D. Zhang, *Holographic entropy inequalities and the topology of entanglement wedge nesting*, Phys. Rev. D 109, L101903 (2024). DOI `10.1103/PhysRevD.109.L101903`, arXiv:2309.15145.
- B. Czech, Y. Liu and B. Yu, *Two infinite families of facets of the holographic entropy cone*, SciPost Phys. 17, 084 (2024). DOI `10.21468/SciPostPhys.17.3.084`, arXiv:2401.13029.
- S. Hernández-Cuenca, V. E. Hubeny and M. Rota, *The holographic entropy cone from marginal independence*, JHEP 09 (2022) 190. DOI `10.1007/JHEP09(2022)190`, arXiv:2204.00075.

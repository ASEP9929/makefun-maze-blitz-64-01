# 64-Maze Blitz: Fastest Python Solver Wins

[![bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ASEP9929/makefun-maze-blitz-64-01/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ASEP9929/makefun-maze-blitz-64-01/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
bounty on make.fun — a fast Python 3.13 exact shortest-path solver for
batches of up to 64 grid mazes. Free to enter; top 3 fastest solvers share
$2.00 USDC.

## What it does

`main.py` reads a batch of 2D grid mazes and writes one line per maze: the
minimum number of 4-directional steps from `S` to `E`, or `-1` if `E` is
unreachable. Input line 1 is `T` (1..64); each maze starts with `R C`
(2 <= R, C <= 120), followed by `R` lines of `C` characters (`.`, `#`, `S`,
`E`). Every hidden test must finish under 0.75 seconds; fastest total CPU
time wins.

## How it runs

In grading, the program reads the batch from `/input/<id>.in` and writes
its answers to `/output/<id>.out`. Locally (sample check) it reads standard
input and prints to standard output when no `/input` file exists:

```sh
python3 main.py < sample.txt | python3 check_sample.py
# Sample passed.
```

## Approach

Layer-by-layer breadth-first search from `S` over a flat grid padded with
a one-cell wall border, so the inner loop needs no bounds checks. Speed
comes from doing the heavy work in C and keeping the Python loop minimal:

- whole input read at once and split into tokens with bytes `split()`;
- visited map built with one `bytes.translate` (`#` -> blocked, else open);
- `S`/`E` located with `bytes.find`; `E` marked with a sentinel so each
  neighbour needs a single visited lookup;
- two reused frontier lists (no allocation per layer), unrolled
  4-neighbour checks, early exit on reaching `E`.

Forward-only BFS: when `S` is boxed inside a small pocket, the search quits
almost immediately instead of exploring the whole open maze from `E`.

See [SPEC.md](SPEC.md) for the full spec, complexity, and measured times.

## Measured times (local, CPython 3.12)

| Input | Time |
| --- | --- |
| Public practice test (~212,000 cells) | ~116 ms |
| Synthetic worst case, 64 x 120x120 (921,600 cells) | ~302 ms |
| Synthetic serpentine batch, 64 x 120x120 | ~245 ms |
| Synthetic pocket-unreachable batch, 64 x 120x120 | ~57 ms |

All far below the 0.75 s cap (the synthetic worst case holds ~3.7x the
250,000-cell cap of a hidden test).

## Files

- `main.py` — the solver (entrypoint, repo root).
- `SPEC.md` — task spec, algorithm, and measured times.
- `check_sample.py` — the sample check from the bounty listing.
- `LICENSE` — MIT.

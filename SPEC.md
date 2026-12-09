# 64-Maze Blitz: Fastest Python Solver Wins — SPEC

## Task

Write `main.py` (Python 3.13, standard library only) that reads a batch of 2D
grid mazes and writes one line per maze: the minimum number of 4-directional
steps from `S` to `E`, or `-1` if `E` is unreachable.

## Input / output contract

- The program reads the batch from `/input/<id>.in` (the only file in
  `/input`) and writes its answers to `/output/<id>.out`. When no `/input`
  file exists (local sample check), it reads standard input and prints the
  answers to standard output instead.
- Line 1: integer `T` (1..64). Each maze: a line `R C` (2 <= R, C <= 120),
  then `R` lines of exactly `C` characters: `.` open, `#` wall, `S` start,
  `E` exit. Exactly one `S` and one `E` per maze, on different cells.
- Output: `T` lines, one integer per maze, in input order. No extra lines.
- Time cap per hidden test: 0.75 s wall time for the whole run, Python
  startup included. A hidden test holds at most 250,000 cells in total.

## Algorithm

Breadth-first search from `S`, layer by layer, over a flat grid padded with
a one-cell wall border so no bounds check is needed per step.

1. Read the whole input at once (`sys.stdin.buffer.read` / file read) and
   split it into tokens with bytes `split()` (C speed). Tokens are `T`, then
   per maze `R`, `C`, then `R` row strings.
2. Per maze, build the padded flat grid by joining the rows with a `#`
   column on each side and `#` rows top and bottom.
3. Build the visited map with one C-level `bytes.translate`: `#` -> 1
   (blocked), everything else -> 0 (open). `S`/`E` are located with
   `bytes.find` (C speed). `E` is marked with sentinel value 2, so the
   inner loop needs a single `vis[v]` lookup per neighbour to tell open /
   blocked / target apart.
4. Layer-by-layer BFS with two reused frontier lists (no allocation per
   layer) and unrolled 4-neighbour checks. The distance is the layer count;
   the search stops the moment a neighbour is the target sentinel.
5. If the frontier empties, the answer is `-1`.

Forward-only BFS (not bidirectional): on the hidden tests where `S` is shut
inside a small walled pocket while the rest of the maze is open, a search
from `S` quits almost immediately, while a search from `E` would have to
explore the whole open area.

## Complexity

- Time: O(cells) per test, one pass over the grid plus one visit per
  reachable open cell; four neighbour lookups per visited cell.
- Memory: O(cells) — the padded grid plus one byte per cell for visited.

## Measured times (local, CPython 3.12, this VM)

- Public practice test (`p1-practice`, ~212,000 cells): ~116–125 ms per run.
- Synthetic worst case, 64 mazes of 120x120 (921,600 cells, ~3.7x the
  hidden-test cell cap): ~302–313 ms per run.
- Synthetic serpentine batch, 64 mazes of 120x120: ~245 ms per run.
- Synthetic pocket-unreachable batch, 64 mazes of 120x120: ~57 ms per run.

All far below the 0.75 s cap. The reference program takes 0.09–0.21 s of
wall time on a hidden test on the graders; this solver is in the same range
locally on inputs several times larger than any hidden test.

## Verification

- All 3 public examples (`ex1-brief`, `ex2-edges`, `p1-practice`) match
  their reference outputs exactly.
- Cross-checked against an independent slow reference BFS (deque over
  (row, col) pairs) on 6 random batches of 64 mazes each (sizes 2..120,
  kinds: open / random walls / serpentine / rooms): all answers match.
- Sample check: `python3 main.py < sample.txt | python3 check_sample.py`
  prints `Sample passed.`

"""64-Maze Blitz: fastest Python maze solver (version 2).

For each maze in a batch, prints the fewest steps from S to E (4-neighbour
moves, no wrapping), or -1 when E is unreachable.

Speed-oriented design:
  * Whole input read at once and whitespace-split; maze rows have no spaces so
    each row is one bytes token.
  * Grid stored flat as one bytearray padded on all sides with walls, so
    neighbour indices are just cur +/- width +/- 1 with no bounds checks
    (padding cells are walls).
  * Distances in a flat list, unvisited = 0, stored value = distance + 1, so
    the visited test is a single truthiness check (`not dist[nb]`) and the
    neighbour distance is read straight out of `dist[cur]` (no subtraction).
  * BFS queue is a pre-allocated flat list of ints with head/tail cursors
    (no deque calls, no per-cell tuples).
  * Four neighbour checks unrolled; search stops the instant E is discovered
    (first discovery in BFS order is the shortest distance).
  * Hot names (wall, width, grid, dist, q, end) bound to locals inside the
    per-maze loop to avoid global/attribute lookups.
"""

import os
import sys

WALL = 35   # ord('#')
START = 83  # ord('S')
EXIT = 69   # ord('E')


def solve_file(path):
    with open(path, "rb") as f:
        data = f.read()

    tokens = data.split()
    t = int(tokens[0])
    idx = 1
    results = []
    wall = WALL

    for _ in range(t):
        R = int(tokens[idx])
        C = int(tokens[idx + 1])
        idx += 2

        width = C + 2
        n = (R + 2) * width
        grid = bytearray(b"#" * n)          # padded with walls
        base0 = width + 1                   # first real cell of row 0
        start = end = -1

        for r in range(R):
            row = tokens[idx]
            idx += 1
            base = base0 + r * width
            grid[base:base + C] = row       # C-level copy of the row
            s = row.find(START)
            if s >= 0:
                start = base + s
            e = row.find(EXIT)
            if e >= 0:
                end = base + e

        # dist[x] = 0 means unvisited; otherwise dist[x] = distance(x) + 1
        dist = [0] * n
        dist[start] = 1                     # distance 0 -> stored as 1
        q = [0] * (R * C)
        head = 0
        tail = 1
        q[0] = start
        w = width
        endv = end
        ans = -1

        while head < tail:
            cur = q[head]
            head += 1
            nd = dist[cur]                  # neighbour distance (= dist[cur])

            nb = cur - w
            if grid[nb] != wall and not dist[nb]:
                if nb == endv:
                    ans = nd
                    break
                dist[nb] = nd + 1
                q[tail] = nb
                tail += 1

            nb = cur + w
            if grid[nb] != wall and not dist[nb]:
                if nb == endv:
                    ans = nd
                    break
                dist[nb] = nd + 1
                q[tail] = nb
                tail += 1

            nb = cur - 1
            if grid[nb] != wall and not dist[nb]:
                if nb == endv:
                    ans = nd
                    break
                dist[nb] = nd + 1
                q[tail] = nb
                tail += 1

            nb = cur + 1
            if grid[nb] != wall and not dist[nb]:
                if nb == endv:
                    ans = nd
                    break
                dist[nb] = nd + 1
                q[tail] = nb
                tail += 1

        if ans < 0:
            ans = dist[end] - 1             # -1 if unreachable
        results.append(str(ans))

    return "\n".join(results) + "\n"


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) == 2:
        in_dir, out_dir = args[0], args[1]
    else:
        in_dir, out_dir = "/input", "/output"

    names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
    os.makedirs(out_dir, exist_ok=True)

    for name in names:
        text = solve_file(os.path.join(in_dir, name))
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as f:
            f.write(text)


if __name__ == "__main__":
    main()

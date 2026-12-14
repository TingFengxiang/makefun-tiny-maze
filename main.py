"""Tiny maze shortest path: BFS from S to E, fewest steps or -1.

Grading reads /input/<id>.in and writes /output/<id>.out; stdin/stdout
are only a local-preview fallback.
"""
import os
import sys
from collections import deque

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def shortest(grid, rows, cols, start, goal):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        if (x, y) == goal:
            return dist[(x, y)]
        for dx, dy in STEPS:
            nxt = (x + dx, y + dy)
            if 0 <= nxt[0] < rows and 0 <= nxt[1] < cols and grid[nxt[0]][nxt[1]] != '#' and nxt not in dist:
                dist[nxt] = dist[(x, y)] + 1
                queue.append(nxt)
    return -1


def solve(data):
    lines = data.splitlines()
    cases = int(lines[0])
    idx = 1
    answers = []
    for _ in range(cases):
        while not lines[idx].strip():
            idx += 1
        rows, cols = map(int, lines[idx].split())
        idx += 1
        grid = lines[idx:idx + rows]
        idx += rows
        start = goal = None
        for x in range(rows):
            for y in range(cols):
                if grid[x][y] == 'S':
                    start = (x, y)
                if grid[x][y] == 'E':
                    goal = (x, y)
        answers.append(str(shortest(grid, rows, cols, start, goal)))
    return '\n'.join(answers)


def run():
    try:
        names = [n for n in sorted(os.listdir('/input')) if n.endswith('.in')]
    except OSError:
        names = []
    if names:
        with open(os.path.join('/input', names[0]), encoding='utf-8') as f:
            result = solve(f.read())
        os.makedirs('/output', exist_ok=True)
        with open(os.path.join('/output', names[0][:-3] + '.out'), 'w', encoding='utf-8') as f:
            f.write(result + '\n')
    else:
        print(solve(sys.stdin.read()))


if __name__ == '__main__':
    run()

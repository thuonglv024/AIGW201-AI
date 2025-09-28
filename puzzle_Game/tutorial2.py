import heapq
import itertools

def is_solvable(state, n):
    seq = [x for x in state if x != 0]
    inv = 0
    for i in range(len(seq)):
        for j in range(i+1, len(seq)):
            if seq[i] > seq[j]:
                inv += 1
    if n % 2 == 1:
        return inv % 2 == 0
    else:
        blank_idx = state.index(0)
        row_from_top = blank_idx // n
        row_from_bottom = n - row_from_top
        if row_from_bottom % 2 == 0:
            return inv % 2 == 1
        else:
            return inv % 2 == 0

def manhattan(state, n):
    dist = 0
    for idx, val in enumerate(state):
        if val == 0:
            continue
        target = val - 1
        r1, c1 = divmod(idx, n)
        r2, c2 = divmod(target, n)
        dist += abs(r1 - r2) + abs(c1 - c2)
    return dist

def neighbors(state, n):
    b = state.index(0)
    r, c = divmod(b, n)
    moves = []
    for dr, dc, action in [(-1,0,'up'), (1,0,'down'), (0,-1,'left'), (0,1,'right')]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n:
            nb = nr * n + nc
            lst = list(state)
            lst[b], lst[nb] = lst[nb], lst[b]
            moves.append((tuple(lst), action))
    return moves

def reconstruct_path(came_from, end):
    path = []
    cur = end
    while came_from[cur][0] is not None:
        parent, action = came_from[cur]
        path.append(action)
        cur = parent
    path.reverse()
    return path

def astar(start, n, heuristic=manhattan):
    goal = tuple(list(range(1, n*n)) + [0])
    if start == goal:
        return []
    if not is_solvable(start, n):
        return None
    counter = itertools.count()
    open_heap = []
    g_score = {start: 0}
    f0 = heuristic(start, n)
    heapq.heappush(open_heap, (f0, 0, next(counter), start))
    came_from = {start: (None, None)}
    closed = set()
    while open_heap:
        f, g, _, current = heapq.heappop(open_heap)
        if current in closed:
            continue
        if current == goal:
            return reconstruct_path(came_from, current)
        closed.add(current)
        for neigh, action in neighbors(current, n):
            tentative_g = g_score[current] + 1
            if tentative_g < g_score.get(neigh, float('inf')):
                g_score[neigh] = tentative_g
                came_from[neigh] = (current, action)
                heapq.heappush(open_heap, (tentative_g + heuristic(neigh, n), tentative_g, next(counter), neigh))
    return None

if __name__ == "__main__":
    # Example: 8-puzzle (3x3)
    start = (3,5,8,
             4,2,1,
             7,0,6)   # initial state
    n = 3
    moves = astar(start, n)
    if moves is None:
        print("This puzzle is unsolvable.")
    else:
        print("Moves to solve:", moves)

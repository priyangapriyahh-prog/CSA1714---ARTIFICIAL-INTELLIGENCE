from collections import deque
def bfs(start, goal):
    queue = deque([(start, [])])
    visited = set()
    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path + [state]
        if tuple(state) in visited:
            continue
        visited.add(tuple(state))
        zero = state.index(0)
        moves = [-3, 3, -1, 1]
        for move in moves:
            new_pos = zero + move
            if 0 <= new_pos < 9:
                if move == -1 and zero % 3 == 0:
                    continue
                if move == 1 and zero % 3 == 2:
                    continue
                new_state = state[:]
                new_state[zero], new_state[new_pos] = (
                    new_state[new_pos], new_state[zero]
                )
                if tuple(new_state) not in visited:
                    queue.append((new_state, path + [state]))
    return None
start = [1, 2, 3,
         4, 0, 6,
         7, 5, 8]
goal = [1, 2, 3,
        4, 5, 6,
        7, 8, 0]
result = bfs(start, goal)
if result:
    print("Solution:")
    for state in result:
        print(state[:3])
        print(state[3:6])
        print(state[6:])
        print()
else:
    print("No solution found")

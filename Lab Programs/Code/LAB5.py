def is_valid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False
    if m > 0 and c > m:
        return False
    rm, rc = 3 - m, 3 - c
    if rm > 0 and rc > rm:
        return False
    return True
def dfs(state, path, visited):
    if state == (0, 0, 0):
        return path + [state]
    m, c, boat = state
    moves = [(1, 0), (2, 0), (0, 1),
             (0, 2), (1, 1)]
    for dm, dc in moves:
        if boat == 1:
            new_state = (m-dm, c-dc, 0)
        else:
            new_state = (m+dm, c+dc, 1)

        if (is_valid(new_state[0], new_state[1])
            and new_state not in visited):

            result = dfs(new_state,
                         path + [state],
                         visited | {new_state})
            if result:
                return result
    return None
start = (3, 3, 1)
solution = dfs(start, [], {start})
if solution:
    print("Sequence of States:")
    for state in solution:
        print(state)
else:
    print("No solution found")

# Experiment 2B: 8-Puzzle using IDDFS

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MOVES = {"Up": -3, "Down": 3, "Left": -1, "Right": 1}


def print_state(state):
    for i in range(0, 9, 3):
        row = state[i:i + 3]
        print(" ".join(str(x) if x != 0 else "_" for x in row))
    print()


def get_neighbors(state):
    neighbors = []
    zero_index = state.index(0)
    row, col = divmod(zero_index, 3)
    possible = []
    if row > 0:
        possible.append("Up")
    if row < 2:
        possible.append("Down")
    if col > 0:
        possible.append("Left")
    if col < 2:
        possible.append("Right")
    for move in possible:
        new_index = zero_index + MOVES[move]
        new_state = list(state)
        new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]
        neighbors.append((move, tuple(new_state)))
    return neighbors


def dls(state, goal, depth_limit, path, visited, nodes_counter):
    nodes_counter[0] += 1
    if state == goal:
        return path
    if depth_limit == 0:
        return None

    for move, next_state in get_neighbors(state):
        if next_state not in visited:
            visited.add(next_state)
            result = dls(next_state, goal, depth_limit - 1, path + [(move, next_state)], visited, nodes_counter)
            if result is not None:
                return result
            visited.remove(next_state)  # backtrack for other paths
    return None


def iddfs(start, goal, max_depth=30):
    total_nodes = 0
    for depth in range(max_depth + 1):
        nodes_counter = [0]
        visited = {start}
        result = dls(start, goal, depth, [], visited, nodes_counter)
        total_nodes += nodes_counter[0]
        if result is not None:
            return result, depth, total_nodes
    return None, max_depth, total_nodes


def main():
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    print("8-Puzzle using IDDFS")
    print("Start State:")
    print_state(start)
    print("Goal State:")
    print_state(GOAL)

    path, found_depth, nodes = iddfs(start, GOAL, max_depth=20)
    if path is None:
        print("No solution found.")
    else:
        print("Solution found at depth:", found_depth)
        print("Moves:", [m for m, _ in path])
        print("Number of moves:", len(path))
        print("Nodes explored (total):", nodes)
        print("\nSteps:")
        print_state(start)
        for move, state in path:
            print("Move:", move)
            print_state(state)


if __name__ == "__main__":
    main()

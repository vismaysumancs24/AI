# Experiment 3B: A* Search using Manhattan Distance Heuristic

import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MOVES = {"Up": -3, "Down": 3, "Left": -1, "Right": 1}


def print_state(state):
    for i in range(0, 9, 3):
        print(" ".join(str(x) if x != 0 else "_" for x in state[i:i + 3]))
    print()


def manhattan_distance(state, goal):
    distance = 0
    for value in range(1, 9):
        current_index = state.index(value)
        goal_index = goal.index(value)
        current_row, current_col = divmod(current_index, 3)
        goal_row, goal_col = divmod(goal_index, 3)
        distance += abs(current_row - goal_row) + abs(current_col - goal_col)
    return distance


def get_neighbors(state):
    neighbors = []
    zero_index = state.index(0)
    row, col = divmod(zero_index, 3)
    directions = []
    if row > 0:
        directions.append("Up")
    if row < 2:
        directions.append("Down")
    if col > 0:
        directions.append("Left")
    if col < 2:
        directions.append("Right")
    for move in directions:
        new_index = zero_index + MOVES[move]
        new_state = list(state)
        new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]
        neighbors.append((move, tuple(new_state)))
    return neighbors


def a_star(start, goal):
    pq = []
    g = 0
    h = manhattan_distance(start, goal)
    heapq.heappush(pq, (g + h, g, start, []))
    visited = {start: 0}
    nodes_explored = 0

    while pq:
        f, g_cost, current, path = heapq.heappop(pq)
        nodes_explored += 1
        if current == goal:
            return path, nodes_explored
        for move, next_state in get_neighbors(current):
            new_g = g_cost + 1
            if next_state not in visited or new_g < visited[next_state]:
                visited[next_state] = new_g
                new_h = manhattan_distance(next_state, goal)
                heapq.heappush(pq, (new_g + new_h, new_g, next_state, path + [(move, next_state)]))
    return None, nodes_explored


def main():
    start = (1, 2, 3, 0, 4, 6, 7, 5, 8)
    print("A* Search - Manhattan Distance Heuristic")
    print("Start State:")
    print_state(start)
    print("Goal State:")
    print_state(GOAL)
    print("Initial heuristic (Manhattan):", manhattan_distance(start, GOAL))

    path, nodes = a_star(start, GOAL)
    if path is None:
        print("No solution found.")
    else:
        print("Moves:", [m for m, _ in path])
        print("Number of moves:", len(path))
        print("Nodes explored:", nodes)
        print("\nSteps:")
        print_state(start)
        for move, state in path:
            print("Move:", move)
            print_state(state)


if __name__ == "__main__":
    main()

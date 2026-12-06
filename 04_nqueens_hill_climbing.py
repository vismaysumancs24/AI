# Experiment 4: N-Queens using Hill Climbing with Random Restart

import random


def compute_conflicts(state):
    # state[col] = row
    conflicts = 0
    n = len(state)
    for i in range(n):
        for j in range(i + 1, n):
            same_row = state[i] == state[j]
            same_diag = abs(state[i] - state[j]) == abs(i - j)
            if same_row or same_diag:
                conflicts += 1
    return conflicts


def get_best_neighbor(state):
    n = len(state)
    current_conflicts = compute_conflicts(state)
    best_state = state[:]
    best_conflicts = current_conflicts

    for col in range(n):
        original_row = state[col]
        for row in range(n):
            if row == original_row:
                continue
            new_state = state[:]
            new_state[col] = row
            new_conflicts = compute_conflicts(new_state)
            # Choose strictly better neighbor
            if new_conflicts < best_conflicts:
                best_state = new_state
                best_conflicts = new_conflicts

    return best_state, best_conflicts


def hill_climbing_with_random_restart(n, max_restarts=100, max_steps=100):
    for restart in range(max_restarts):
        current = [random.randrange(n) for _ in range(n)]
        current_conflicts = compute_conflicts(current)

        for step in range(max_steps):
            if current_conflicts == 0:
                return current, restart, step

            neighbor, neighbor_conflicts = get_best_neighbor(current)

            # Local optimum / plateau: restart
            if neighbor_conflicts >= current_conflicts:
                break

            current = neighbor
            current_conflicts = neighbor_conflicts

            if current_conflicts == 0:
                return current, restart, step + 1

    return None, max_restarts, max_steps


def print_board(state):
    n = len(state)
    for row in range(n):
        line = []
        for col in range(n):
            if state[col] == row:
                line.append("Q")
            else:
                line.append(".")
        print(" ".join(line))
    print()


def main():
    random.seed(42)  # For reproducible output
    n = 8
    print("N-Queens using Hill Climbing with Random Restart")
    print("N =", n)

    solution, restarts_used, steps = hill_climbing_with_random_restart(n)

    if solution is None:
        print("No solution found within limits.")
    else:
        print("Solution found!")
        print("State (column -> row):", solution)
        print("Restarts used:", restarts_used)
        print("Steps in final run:", steps)
        print("Conflicts:", compute_conflicts(solution))
        print("\nBoard:")
        print_board(solution)


if __name__ == "__main__":
    main()

# Experiment 5: 8-Queens using Simulated Annealing

import math
import random


def compute_conflicts(state):
    conflicts = 0
    n = len(state)
    for i in range(n):
        for j in range(i + 1, n):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1
    return conflicts


def random_neighbor(state):
    n = len(state)
    new_state = state[:]
    col = random.randrange(n)
    new_row = random.randrange(n)
    # Ensure a different position when possible
    while new_row == new_state[col] and n > 1:
        new_row = random.randrange(n)
    new_state[col] = new_row
    return new_state


def simulated_annealing(n=8, initial_temp=100.0, cooling_rate=0.95, max_iterations=10000):
    current = [random.randrange(n) for _ in range(n)]
    current_conflicts = compute_conflicts(current)
    temperature = initial_temp

    for iteration in range(max_iterations):
        if current_conflicts == 0:
            return current, iteration, temperature

        if temperature <= 0.0001:
            break

        neighbor = random_neighbor(current)
        neighbor_conflicts = compute_conflicts(neighbor)
        delta = neighbor_conflicts - current_conflicts  # negative is better

        if delta < 0:
            current = neighbor
            current_conflicts = neighbor_conflicts
        else:
            probability = math.exp(-delta / temperature)
            if random.random() < probability:
                current = neighbor
                current_conflicts = neighbor_conflicts

        temperature = temperature * cooling_rate

    return (current if current_conflicts == 0 else None), max_iterations, temperature


def print_board(state):
    n = len(state)
    for row in range(n):
        line = []
        for col in range(n):
            line.append("Q" if state[col] == row else ".")
        print(" ".join(line))
    print()


def main():
    random.seed(1)  # For reproducible output
    print("8-Queens using Simulated Annealing")
    solution, iterations, final_temp = simulated_annealing(
        n=8,
        initial_temp=100.0,
        cooling_rate=0.95,
        max_iterations=10000
    )

    if solution is None:
        print("No solution found within limits. Try changing seed/parameters.")
        print("Final temperature:", round(final_temp, 6))
    else:
        print("Solution found!")
        print("State (column -> row):", solution)
        print("Iterations:", iterations)
        print("Final temperature:", round(final_temp, 6))
        print("Conflicts:", compute_conflicts(solution))
        print("\nBoard:")
        print_board(solution)


if __name__ == "__main__":
    main()
